// OpenAI API 관리 시스템 - 프론트엔드 JavaScript

// 전역 변수
let currentTab = 'chat';

// DOM 로드 완료 후 초기화
document.addEventListener('DOMContentLoaded', () => {
    initializeApp();
});

// 앱 초기화
function initializeApp() {
    checkServerHealth();
    setupTabs();
    setupChatTab();
    setupCompletionTab();
    setupModelsTab();
}

// 서버 상태 확인
async function checkServerHealth() {
    try {
        const response = await fetch('/api/health');
        const data = await response.json();

        const statusEl = document.getElementById('apiStatus');
        const indicator = statusEl.querySelector('.status-indicator');
        const text = statusEl.querySelector('.status-text');

        if (data.status === 'healthy') {
            indicator.classList.add('healthy');
            text.textContent = `서버 정상 작동 중 (API: ${data.api_key_status})`;
        } else {
            text.textContent = '서버 오류';
        }
    } catch (error) {
        console.error('서버 상태 확인 실패:', error);
        const text = document.querySelector('.status-text');
        text.textContent = '서버 연결 실패';
    }
}

// 탭 설정
function setupTabs() {
    const tabButtons = document.querySelectorAll('.tab-button');
    const tabContents = document.querySelectorAll('.tab-content');

    tabButtons.forEach(button => {
        button.addEventListener('click', () => {
            const tabName = button.dataset.tab;

            // 모든 탭 비활성화
            tabButtons.forEach(btn => btn.classList.remove('active'));
            tabContents.forEach(content => content.classList.remove('active'));

            // 선택된 탭 활성화
            button.classList.add('active');
            document.getElementById(`${tabName}-tab`).classList.add('active');

            currentTab = tabName;
        });
    });
}

// 채팅 탭 설정
function setupChatTab() {
    const sendBtn = document.getElementById('chatSendBtn');
    const input = document.getElementById('chatInput');
    const tempSlider = document.getElementById('chatTemperature');
    const tempValue = document.getElementById('tempValue');

    // Temperature 슬라이더
    tempSlider.addEventListener('input', (e) => {
        tempValue.textContent = e.target.value;
    });

    // 전송 버튼
    sendBtn.addEventListener('click', sendChatMessage);

    // Enter 키로 전송 (Shift+Enter는 줄바꿈)
    input.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendChatMessage();
        }
    });
}

// 채팅 메시지 전송
async function sendChatMessage() {
    const input = document.getElementById('chatInput');
    const message = input.value.trim();

    if (!message) return;

    const model = document.getElementById('chatModel').value;
    const temperature = parseFloat(document.getElementById('chatTemperature').value);
    const maxTokens = parseInt(document.getElementById('chatMaxTokens').value);

    // 사용자 메시지 표시
    addChatMessage('user', message);
    input.value = '';

    // 버튼 비활성화
    const sendBtn = document.getElementById('chatSendBtn');
    sendBtn.disabled = true;
    sendBtn.textContent = '전송 중...';

    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message,
                model,
                temperature,
                max_tokens: maxTokens
            })
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || '요청 실패');
        }

        const data = await response.json();

        // AI 응답 표시
        addChatMessage('assistant', data.response);

        // 사용량 정보 표시
        displayUsage('chatUsage', data.usage);

    } catch (error) {
        console.error('채팅 오류:', error);
        addChatMessage('system', `오류: ${error.message}`);
    } finally {
        sendBtn.disabled = false;
        sendBtn.textContent = '전송';
    }
}

// 채팅 메시지 추가
function addChatMessage(role, content) {
    const messagesContainer = document.getElementById('chatMessages');

    // 환영 메시지 제거
    const welcomeMsg = messagesContainer.querySelector('.welcome-message');
    if (welcomeMsg) {
        welcomeMsg.remove();
    }

    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}`;

    if (role === 'system') {
        messageDiv.classList.add('error');
    }

    const roleLabels = {
        user: '나',
        assistant: 'AI',
        system: '시스템'
    };

    messageDiv.innerHTML = `
        <div class="message-role">${roleLabels[role]}</div>
        <div class="message-content">${content}</div>
    `;

    messagesContainer.appendChild(messageDiv);

    // 스크롤을 최신 메시지로
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

// 텍스트 완성 탭 설정
function setupCompletionTab() {
    const generateBtn = document.getElementById('completionBtn');
    const tempSlider = document.getElementById('completionTemperature');
    const tempValue = document.getElementById('compTempValue');

    // Temperature 슬라이더
    tempSlider.addEventListener('input', (e) => {
        compTempValue.textContent = e.target.value;
    });

    // 생성 버튼
    generateBtn.addEventListener('click', generateCompletion);
}

// 텍스트 완성 생성
async function generateCompletion() {
    const promptInput = document.getElementById('promptInput');
    const prompt = promptInput.value.trim();

    if (!prompt) {
        alert('프롬프트를 입력하세요.');
        return;
    }

    const model = document.getElementById('completionModel').value;
    const temperature = parseFloat(document.getElementById('completionTemperature').value);
    const maxTokens = parseInt(document.getElementById('completionMaxTokens').value);

    const generateBtn = document.getElementById('completionBtn');
    const resultBox = document.getElementById('completionResult');

    generateBtn.disabled = true;
    generateBtn.textContent = '생성 중...';
    resultBox.textContent = '생성 중...';

    try {
        const response = await fetch('/api/completion', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                prompt,
                model,
                temperature,
                max_tokens: maxTokens
            })
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || '요청 실패');
        }

        const data = await response.json();

        // 결과 표시
        resultBox.textContent = prompt + data.completion;

        // 사용량 정보 표시
        displayUsage('completionUsage', data.usage);

    } catch (error) {
        console.error('완성 생성 오류:', error);
        resultBox.innerHTML = `<span class="error">오류: ${error.message}</span>`;
    } finally {
        generateBtn.disabled = false;
        generateBtn.textContent = '생성';
    }
}

// 모델 목록 탭 설정
function setupModelsTab() {
    const refreshBtn = document.getElementById('refreshModelsBtn');
    refreshBtn.addEventListener('click', loadModels);

    // 초기 로드
    loadModels();
}

// 모델 목록 로드
async function loadModels() {
    const modelsList = document.getElementById('modelsList');
    modelsList.innerHTML = '<p class="loading">로딩 중...</p>';

    try {
        const response = await fetch('/api/models');

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || '요청 실패');
        }

        const data = await response.json();

        if (data.models && data.models.length > 0) {
            modelsList.innerHTML = '';
            data.models.forEach(model => {
                const modelItem = document.createElement('div');
                modelItem.className = 'model-item';
                modelItem.textContent = model;
                modelsList.appendChild(modelItem);
            });
        } else {
            modelsList.innerHTML = '<p class="loading">사용 가능한 모델이 없습니다.</p>';
        }

    } catch (error) {
        console.error('모델 로드 오류:', error);
        modelsList.innerHTML = `<p class="error">오류: ${error.message}</p>`;
    }
}

// 사용량 정보 표시
function displayUsage(elementId, usage) {
    const usageEl = document.getElementById(elementId);
    usageEl.innerHTML = `
        <strong>토큰 사용량:</strong>
        프롬프트: ${usage.prompt_tokens} |
        완성: ${usage.completion_tokens} |
        전체: ${usage.total_tokens}
    `;
}
