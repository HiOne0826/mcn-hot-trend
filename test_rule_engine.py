#!/usr/bin/env python3
"""
测试规则引擎配置化功能
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.evaluator.rule_based import evaluate_trend

def test_rule_engine():
    """测试规则引擎"""
    print("=== 测试规则引擎配置化功能 ===")
    
    # 测试用例1：超级大瓜（高热度+多平台）
    test_trend_1 = {
        "keyword": "明星出轨事件",
        "heat_current": 800000,
        "heat_1h_increase": 250000,
        "platforms": "抖音,微博,知乎"
    }
    
    # 测试用例2：大瓜（高热度）
    test_trend_2 = {
        "keyword": "网红偷税被查",
        "heat_current": 600000,
        "heat_1h_increase": 50000,
        "platforms": "微博"
    }
    
    # 测试用例3：中瓜
    test_trend_3 = {
        "keyword": "某主播离婚",
        "heat_current": 300000,
        "heat_1h_increase": 30000,
        "platforms": "抖音"
    }
    
    # 测试用例4：小瓜
    test_trend_4 = {
        "keyword": "某演员新剧开机",
        "heat_current": 50000,
        "heat_1h_increase": 5000,
        "platforms": "百度"
    }
    
    test_cases = [
        ("超级大瓜测试", test_trend_1),
        ("大瓜测试", test_trend_2),
        ("中瓜测试", test_trend_3),
        ("小瓜测试", test_trend_4)
    ]
    
    for test_name, test_data in test_cases:
        print(f"\n--- {test_name} ---")
        result = evaluate_trend(test_data)
        print(f"原始数据: {test_data}")
        print(f"评估结果:")
        print(f"  瓜级: {result['ai_level']} (颜色: {result['ai_level_color']})")
        print(f"  类目: {result['ai_category']}")
        print(f"  风险等级: {result['ai_risk_level']} (颜色: {result['ai_risk_color']})")
        print(f"  推荐账号类型: {result['ai_recommend_account_type']}")
        print(f"  建议: {result['ai_suggestion']}")
        print(f"  置信度: {result['ai_confidence']}")

if __name__ == "__main__":
    test_rule_engine()
