// 页面加载完成后执行
document.addEventListener('DOMContentLoaded', function() {
    // 加载热点数据
    loadTrends();
    
    // 刷新按钮点击事件
    document.getElementById('refresh-btn').addEventListener('click', function() {
        refreshTrends();
    });
    
    // 筛选事件
    document.querySelectorAll('.filter-checkbox').forEach(checkbox => {
        checkbox.addEventListener('change', function() {
            loadTrends();
        });
    });
    
    // 排序事件
    document.getElementById('sort-select').addEventListener('change', function() {
        loadTrends();
    });
});

// 加载热点数据
async function loadTrends() {
    // 获取筛选条件
    const selectedLevels = Array.from(document.querySelectorAll('input[name="level"]:checked')).map(cb => cb.value);
    const selectedRisks = Array.from(document.querySelectorAll('input[name="risk"]:checked')).map(cb => cb.value);
    const selectedCategories = Array.from(document.querySelectorAll('input[name="category"]:checked')).map(cb => cb.value);
    const selectedPlatforms = Array.from(document.querySelectorAll('input[name="platform"]:checked')).map(cb => cb.value);
    const sortBy = document.getElementById('sort-select').value;
    
    // 构建查询参数
    const params = new URLSearchParams();
    if (selectedLevels.length > 0) {
        selectedLevels.forEach(level => {
            params.append('level', level);
        });
    }
    if (selectedRisks.length > 0 && selectedRisks[0] !== '全部') {
        params.append('risk_level', selectedRisks[0]);
    }
    if (selectedCategories.length > 0 && !selectedCategories.includes('全部')) {
        selectedCategories.forEach(category => {
            params.append('category', category);
        });
    }
    if (selectedPlatforms.length > 0 && !selectedPlatforms.includes('全部')) {
        selectedPlatforms.forEach(platform => {
            params.append('platform', platform);
        });
    }
    params.append('sort_by', sortBy);
    params.append('limit', 200);  // 限制数据量为200行
    
    try {
        const response = await fetch(`/api/trends?${params.toString()}`);
        const trends = await response.json();
        renderTrends(trends);
    } catch (error) {
        console.error('Error loading trends:', error);
    }
}

// 刷新热点数据
async function refreshTrends() {
    try {
        const response = await fetch('/api/refresh', { method: 'POST' });
        const result = await response.json();
        if (result.status === 'success') {
            alert('刷新成功！');
            loadTrends();
        }
    } catch (error) {
        console.error('Error refreshing trends:', error);
    }
}

// 渲染热点列表
function renderTrends(trends) {
    const container = document.getElementById('trends-container');
    container.innerHTML = '';
    
    if (trends.length === 0) {
        container.innerHTML = '<div class="text-center py-10">暂无热点数据</div>';
        return;
    }
    
    trends.forEach(trend => {
        const card = document.createElement('div');
        card.className = 'card';
        
        // 确定标签样式
        let levelClass = 'tag-small';
        if (trend.ai_level === '超级大瓜') levelClass = 'tag-super-hot';
        else if (trend.ai_level === '大瓜') levelClass = 'tag-hot';
        else if (trend.ai_level === '中瓜') levelClass = 'tag-medium';
        
        let riskClass = 'tag-risk-low';
        if (trend.ai_risk_level === '中') riskClass = 'tag-risk-medium';
        else if (trend.ai_risk_level === '高') riskClass = 'tag-risk-high';
        else if (trend.ai_risk_level === '禁做') riskClass = 'tag-risk-forbidden';
        
        card.innerHTML = `
            <div class="flex items-start justify-between mb-3">
                <h3 class="font-jetbrains font-bold text-xl">${trend.keyword}</h3>
                <span class="tag ${levelClass}">${trend.ai_level}</span>
            </div>
            <div class="text-text-secondary mb-3">
                <p>来源：${trend.platforms || '未知'}</p>
                <p>热度：${trend.heat_current || 0} / 涨幅：+${trend.heat_1h_increase || 0}</p>
            </div>
            <div class="flex flex-wrap gap-2">
                <span class="tag ${riskClass}">风险：${trend.ai_risk_level}</span>
                <span class="tag border-gray-300 text-gray-600">${trend.ai_category}</span>
                <span class="tag border-gray-300 text-gray-600">${trend.ai_recommend_account_type}</span>
                ${trend.source_url ? `<a href="${trend.source_url}" target="_blank" class="tag border-accent-color text-accent-color hover:bg-accent-color hover:text-white">查看</a>` : ''}
            </div>
        `;
        
        container.appendChild(card);
    });
}