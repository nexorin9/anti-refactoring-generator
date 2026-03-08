// Anti-Refactoring Generator - Frontend JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // 获取 DOM 元素
    const codeInput = document.getElementById('codeInput');
    const patternSelect = document.getElementById('patternSelect');
    const generateBtn = document.getElementById('generateBtn');
    const exportBtn = document.getElementById('exportBtn');
    const resultCode = document.getElementById('resultCode');
    const helpBtn = document.getElementById('helpBtn');
    const patternDoc = document.getElementById('patternDoc');
    const docContent = document.getElementById('docContent');

    // 检查是否已登录
    const token = localStorage.getItem('authToken');
    if (token) {
        // 已登录，显示历史记录按钮
        loadHistoryBtn.style.display = 'inline-block';
        clearHistoryBtn.style.display = 'inline-block';
    }
    const historyList = document.getElementById('historyList');
    const loadHistoryBtn = document.getElementById('loadHistoryBtn');
    const clearHistoryBtn = document.getElementById('clearHistoryBtn');

    // 实现代码输入监听
    codeInput.addEventListener('input', function() {
        // 可以在这里添加输入验证或实时反馈
    });

    // 实现反模式选择监听
    patternSelect.addEventListener('change', function() {
        // 可以在这里添加选择变化时的反馈
    });

    // 实现生成按钮点击事件
    generateBtn.addEventListener('click', async function() {
        const code = codeInput.value.trim();
        const pattern = patternSelect.value;

        if (!code) {
            alert('请输入代码！');
            return;
        }

        // 显示加载状态
        generateBtn.textContent = 'Generating...';
        generateBtn.disabled = true;

        try {
            // 调用 API
            const response = await fetch(`/api/generate/${pattern}?code=${encodeURIComponent(code)}`);
            const data = await response.json();

            if (data.code) {
                // 显示生成结果
                resultCode.textContent = data.code;
                // 应用代码高亮
                hljs.highlightElement(resultCode);

                // 保存历史记录
                const token = localStorage.getItem('authToken');
                if (token) {
                    try {
                        await fetch('/api/history', {
                            method: 'POST',
                            headers: {
                                'Authorization': `Bearer ${token}`,
                                'Content-Type': 'application/x-www-form-urlencoded'
                            },
                            body: `pattern=${encodeURIComponent(pattern)}&original_code=${encodeURIComponent(code)}&generated_code=${encodeURIComponent(data.code)}`
                        });
                    } catch (err) {
                        console.error('Failed to save history:', err);
                    }
                }
            } else {
                alert('生成失败：' + (data.error || '未知错误'));
            }
        } catch (error) {
            console.error('Error:', error);
            alert('生成失败：' + error.message);
        } finally {
            // 恢复按钮状态
            generateBtn.textContent = 'Generate Anti-Pattern Code';
            generateBtn.disabled = false;
        }
    });

    // 实现导出按钮点击事件
    exportBtn.addEventListener('click', async function() {
        const code = codeInput.value.trim();
        const pattern = patternSelect.value;

        if (!code) {
            alert('请输入代码！');
            return;
        }

        const generatedCode = resultCode.textContent;
        if (!generatedCode) {
            alert('请先生成代码！');
            return;
        }

        // 显示加载状态
        exportBtn.textContent = 'Exporting...';
        exportBtn.disabled = true;

        try {
            // 调用导出 API
            const response = await fetch(`/api/export/${pattern}?code=${encodeURIComponent(code)}`);

            if (response.ok) {
                // 创建下载链接
                const blob = await response.blob();
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                a.download = `anti_pattern_${pattern}.py`;
                document.body.appendChild(a);
                a.click();
                document.body.removeChild(a);
                window.URL.revokeObjectURL(url);
            } else {
                const error = await response.json();
                alert('导出失败：' + (error.detail || '未知错误'));
            }
        } catch (error) {
            console.error('Error:', error);
            alert('导出失败：' + error.message);
        } finally {
            // 恢复按钮状态
            exportBtn.textContent = 'Export Code';
            exportBtn.disabled = false;
        }
    });

    // 添加键盘快捷键支持（Ctrl+Enter 生成）
    codeInput.addEventListener('keydown', function(e) {
        if (e.ctrlKey && e.key === 'Enter') {
            generateBtn.click();
        }
    });

    // 页面加载时自动获取反模式列表
    async function loadPatterns() {
        try {
            const response = await fetch('/api/patterns');
            const patterns = await response.json();

            // 清空现有选项
            patternSelect.innerHTML = '';

            // 添加选项
            patterns.forEach(pattern => {
                const option = document.createElement('option');
                option.value = pattern.id;
                option.textContent = pattern.name;
                patternSelect.appendChild(option);
            });
        } catch (error) {
            console.error('Error loading patterns:', error);
        }
    }

    // 初始化加载反模式列表
    loadPatterns();

    // 实现帮助按钮点击事件
    helpBtn.addEventListener('click', async function() {
        const pattern = patternSelect.value;

        // 显示加载状态
        helpBtn.textContent = 'Loading...';
        helpBtn.disabled = true;

        try {
            // 调用 API 获取反模式文档
            const response = await fetch(`/api/patterns-doc/${pattern}`);
            const doc = await response.json();

            if (doc) {
                // 显示文档内容
                docContent.innerHTML = `
                    <h3>${doc.name}</h3>
                    <p><strong>描述：</strong>${doc.description}</p>
                    <p><strong>为什么不好：</strong>${doc.why_bad}</p>
                    <p><strong>如何修复：</strong>${doc.how_to_fix}</p>
                    <p><strong>示例：</strong><pre><code>${doc.example}</code></pre></p>
                `;
                patternDoc.style.display = 'block';
            } else {
                alert('获取文档失败：' + (doc.error || '未知错误'));
            }
        } catch (error) {
            console.error('Error:', error);
            alert('获取文档失败：' + error.message);
        } finally {
            // 恢复按钮状态
            helpBtn.textContent = 'Help';
            helpBtn.disabled = false;
        }
    });

    // 加载历史记录
    loadHistoryBtn.addEventListener('click', async function() {
        // 从 localStorage 获取 token
        const token = localStorage.getItem('authToken');

        if (!token) {
            alert('请先登录！');
            return;
        }

        loadHistoryBtn.textContent = 'Loading...';
        loadHistoryBtn.disabled = true;

        try {
            const response = await fetch('/api/history', {
                headers: {
                    'Authorization': `Bearer ${token}`
                }
            });

            const data = await response.json();

            if (data.history && data.history.length > 0) {
                historyList.innerHTML = data.history.map(item => `
                    <div style="margin-bottom: 15px; padding: 10px; border-bottom: 1px solid #ddd;">
                        <div style="font-weight: bold; margin-bottom: 5px;">
                            ${item.pattern} - ${new Date(item.created_at).toLocaleString()}
                        </div>
                        <div style="font-size: 12px; color: #666; margin-bottom: 5px;">
                            Original: ${item.original_code.substring(0, 50)}...
                        </div>
                        <div style="font-size: 12px; color: #666;">
                            Generated: ${item.generated_code.substring(0, 50)}...
                        </div>
                        <button onclick="deleteHistoryItem(${item.id})" style="margin-top: 5px; padding: 2px 8px; font-size: 12px;">
                            Delete
                        </button>
                    </div>
                `).join('');
            } else {
                historyList.innerHTML = '<p style="color: #666;">No history yet</p>';
            }
        } catch (error) {
            console.error('Error:', error);
            alert('加载历史记录失败：' + error.message);
        } finally {
            loadHistoryBtn.textContent = 'Load History';
            loadHistoryBtn.disabled = false;
        }
    });

    // 清除所有历史记录
    clearHistoryBtn.addEventListener('click', async function() {
        if (!confirm('确定要清除所有历史记录吗？')) {
            return;
        }

        const token = localStorage.getItem('authToken');

        if (!token) {
            alert('请先登录！');
            return;
        }

        clearHistoryBtn.textContent = 'Clearing...';
        clearHistoryBtn.disabled = true;

        try {
            const response = await fetch('/api/history/clear', {
                method: 'POST',
                headers: {
                    'Authorization': `Bearer ${token}`
                },
                body: 'confirm=yes'
            });

            const data = await response.json();

            if (data.success) {
                alert(data.message);
                historyList.innerHTML = '<p style="color: #666;">No history yet</p>';
            } else {
                alert('清除失败：' + (data.message || '未知错误'));
            }
        } catch (error) {
            console.error('Error:', error);
            alert('清除历史记录失败：' + error.message);
        } finally {
            clearHistoryBtn.textContent = 'Clear All';
            clearHistoryBtn.disabled = false;
        }
    });

    // 删除单条历史记录
    window.deleteHistoryItem = async function(recordId) {
        const token = localStorage.getItem('authToken');

        if (!token) {
            alert('请先登录！');
            return;
        }

        if (!confirm('确定要删除这条历史记录吗？')) {
            return;
        }

        try {
            const response = await fetch(`/api/history/${recordId}`, {
                method: 'DELETE',
                headers: {
                    'Authorization': `Bearer ${token}`
                }
            });

            const data = await response.json();

            if (data.success) {
                alert(data.message);
                loadHistoryBtn.click(); // 重新加载历史记录
            } else {
                alert('删除失败：' + (data.message || '未知错误'));
            }
        } catch (error) {
            console.error('Error:', error);
            alert('删除历史记录失败：' + error.message);
        }
    };
});