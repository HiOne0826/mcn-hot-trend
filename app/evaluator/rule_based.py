import json
import os

class RuleBasedEvaluator:
    def __init__(self, rules_file=None):
        # 加载评估规则
        if rules_file is None:
            # 获取项目根目录
            base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            rules_file = os.path.join(base_dir, "config", "rules.json")
        
        try:
            with open(rules_file, "r", encoding="utf-8") as f:
                self.rules = json.load(f)
        except Exception as e:
            print(f"Failed to load rules: {e}")
            self.rules = {
                "levels": [], 
                "categories": {}, 
                "risk_levels": {},
                "account_matching": {}
            }
    
    def evaluate_trend(self, trend):
        """评估单个热点"""
        # 复制原始热点数据
        result = trend.copy()
        
        # 添加评估结果
        result.update({
            "ai_level": "小瓜",
            "ai_category": "其他",
            "ai_risk_level": "低",
            "ai_recommend_account_type": "综合账号",
            "ai_suggestion": "可做",
            "ai_confidence": 0.8,
            "ai_level_color": "border-gray-400 text-gray-400",
            "ai_risk_color": "border-green-500 text-green-500"
        })
        
        # 评估瓜级
        for level_rule in self.rules.get("levels", []):
            if self._evaluate_condition(level_rule.get("condition"), trend):
                result["ai_level"] = level_rule.get("name")
                result["ai_level_color"] = level_rule.get("tag_color", "border-gray-400 text-gray-400")
                break
        
        # 评估类目
        for category, config in self.rules.get("categories", {}).items():
            keywords = config.get("keywords", [])
            keyword = trend.get("keyword", "") or ""
            if isinstance(keywords, list) and isinstance(keyword, str) and any(keyword_item in keyword for keyword_item in keywords):
                result["ai_category"] = category
                result["ai_risk_level"] = config.get("risk_level", "低")
                # 获取风险等级颜色
                risk_levels = self.rules.get("risk_levels", {})
                if result["ai_risk_level"] in risk_levels:
                    result["ai_risk_color"] = risk_levels[result["ai_risk_level"]].get("color", "border-green-500 text-green-500")
                break
        
        # 账号匹配
        account_matching = self.rules.get("account_matching", {})
        if account_matching:
            # 基于瓜级匹配
            if result["ai_level"] in account_matching:
                result["ai_recommend_account_type"] = account_matching[result["ai_level"]]
            # 基于类目匹配
            elif result["ai_category"] in account_matching:
                result["ai_recommend_account_type"] = account_matching[result["ai_category"]]
        else:
            # 传统匹配逻辑
            if result["ai_level"] in ["超级大瓜", "大瓜"] or result["ai_category"] in ["出轨", "离婚"]:
                result["ai_recommend_account_type"] = "娱乐八卦号"
            elif result["ai_category"] in ["偷税", "法制"]:
                result["ai_recommend_account_type"] = "社会评论号"
            elif result["ai_category"] in ["网红"]:
                result["ai_recommend_account_type"] = "网红账号"
        
        # 风险评估
        if result["ai_risk_level"] == "高":
            result["ai_suggestion"] = "谨慎做"
        elif result["ai_risk_level"] == "禁做":
            result["ai_suggestion"] = "禁做"
        
        # 计算置信度
        result["ai_confidence"] = self._calculate_confidence(result, trend)
        
        return result
    
    def _evaluate_condition(self, condition, trend):
        """评估条件"""
        try:
            # 处理OR条件
            if " OR " in condition:
                conditions = condition.split(" OR ")
                return any(self._evaluate_single_condition(cond.strip(), trend) for cond in conditions)
            # 处理AND条件
            elif " AND " in condition:
                conditions = condition.split(" AND ")
                return all(self._evaluate_single_condition(cond.strip(), trend) for cond in conditions)
            # 单个条件
            else:
                return self._evaluate_single_condition(condition, trend)
        except Exception as e:
            print(f"Condition evaluation error: {e}")
            return False
    
    def _evaluate_single_condition(self, condition, trend):
        """评估单个条件"""
        try:
            if ">" in condition:
                parts = condition.split(">")
                if len(parts) == 2:
                    field, threshold = parts[0].strip(), parts[1].strip()
                    if field == "heat_1h_increase":
                        return trend.get("heat_1h_increase", 0) > int(threshold)
                    elif field == "heat_current":
                        return trend.get("heat_current", 0) > int(threshold)
            elif "<" in condition:
                parts = condition.split("<")
                if len(parts) == 2:
                    field, threshold = parts[0].strip(), parts[1].strip()
                    if field == "heat_1h_increase":
                        return trend.get("heat_1h_increase", 0) < int(threshold)
                    elif field == "heat_current":
                        return trend.get("heat_current", 0) < int(threshold)
            elif "==" in condition:
                parts = condition.split("==")
                if len(parts) == 2:
                    field, value = parts[0].strip(), parts[1].strip().strip('"')
                    return trend.get(field, "") == value
            elif "on_douyin" in condition:
                platforms = trend.get("platforms", "").split(",")
                return "抖音" in platforms
            elif "on_weibo" in condition:
                platforms = trend.get("platforms", "").split(",")
                return "微博" in platforms
            elif "on_zhihu" in condition:
                platforms = trend.get("platforms", "").split(",")
                return "知乎" in platforms
            elif "on_baidu" in condition:
                platforms = trend.get("platforms", "").split(",")
                return "百度" in platforms
            return False
        except Exception as e:
            print(f"Single condition evaluation error: {e}")
            return False
    
    def _calculate_confidence(self, result, trend):
        """计算评估置信度"""
        confidence = 0.7
        
        # 基于热度的置信度提升
        heat_current = trend.get("heat_current", 0)
        if heat_current > 500000:
            confidence += 0.2
        elif heat_current > 200000:
            confidence += 0.1
        
        # 基于平台覆盖的置信度提升
        platform = trend.get("platform", "")
        if platform:
            confidence += 0.05
        
        # 限制置信度范围
        return min(confidence, 0.95)

def evaluate_trend(trend):
    evaluator = RuleBasedEvaluator()
    return evaluator.evaluate_trend(trend)