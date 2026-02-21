// ===== 全局变量 =====
let currentLang = 'cn'; // 默认中文
const langStorageKey = 'resume_lang';

// ===== 页面加载时初始化 =====
document.addEventListener('DOMContentLoaded', function() {
    // 从sessionStorage读取语言设置
    const savedLang = sessionStorage.getItem(langStorageKey);
    if (savedLang === 'en' || savedLang === 'cn') {
        currentLang = savedLang;
        switchLanguage(currentLang, false); // false表示不保存到storage（因为已经读取了）
    } else {
        // 默认中文，设置body属性
        document.body.setAttribute('data-lang', currentLang);
    }
    
    // 初始化所有功能
    initLanguageSwitcher();
    initCopyFunction();
    initBackToTop();
    initMobileMenu();
    initNavHighlight();
    initNavLinks();
    initSkillBars();
    initContactForm();
    initLanguageGreeting();
});

// ===== 中英文双语切换核心功能 =====
function initLanguageSwitcher() {
    const langButtons = document.querySelectorAll('.lang-btn');
    
    langButtons.forEach(btn => {
        btn.addEventListener('click', function() {
            const lang = this.getAttribute('data-lang');
            if (lang !== currentLang) {
                switchLanguage(lang, true);
            }
        });
    });
    
    // 更新按钮状态
    updateLangButtons();
}

function switchLanguage(lang, saveToStorage) {
    currentLang = lang;
    
    // 更新body的data-lang属性
    document.body.setAttribute('data-lang', lang);
    
    // 更新所有带有data-cn和data-en属性的元素
    const elements = document.querySelectorAll('[data-cn][data-en]');
    elements.forEach(element => {
        const cnText = element.getAttribute('data-cn');
        const enText = element.getAttribute('data-en');
        
        if (lang === 'cn') {
            element.textContent = cnText;
        } else {
            element.textContent = enText;
        }
    });
    
    // 更新placeholder属性
    const placeholderElements = document.querySelectorAll('[data-placeholder-cn][data-placeholder-en]');
    placeholderElements.forEach(element => {
        if (lang === 'cn') {
            element.placeholder = element.getAttribute('data-placeholder-cn');
        } else {
            element.placeholder = element.getAttribute('data-placeholder-en');
        }
    });
    
    // 更新title
    const titleElement = document.querySelector('title');
    if (titleElement) {
        if (lang === 'cn') {
            titleElement.textContent = titleElement.getAttribute('data-cn') || '牛楷 - 个人简历';
        } else {
            titleElement.textContent = titleElement.getAttribute('data-en') || 'Niu Kai - Resume';
        }
    }
    
    // 更新按钮状态
    updateLangButtons();
    
    // 保存到sessionStorage
    if (saveToStorage) {
        sessionStorage.setItem(langStorageKey, lang);
    }
}

function updateLangButtons() {
    const langButtons = document.querySelectorAll('.lang-btn');
    langButtons.forEach(btn => {
        const lang = btn.getAttribute('data-lang');
        if (lang === currentLang) {
            btn.classList.add('active');
        } else {
            btn.classList.remove('active');
        }
    });
}

// ===== 一键复制功能 =====
function initCopyFunction() {
    const copyableElements = document.querySelectorAll('.copyable');
    
    copyableElements.forEach(element => {
        element.addEventListener('click', function() {
            const textToCopy = this.getAttribute('data-copy') || this.textContent.trim();
            
            // 使用现代Clipboard API
            if (navigator.clipboard && navigator.clipboard.writeText) {
                navigator.clipboard.writeText(textToCopy).then(() => {
                    showToast(currentLang === 'cn' ? '复制成功！' : 'Copied successfully!');
                }).catch(() => {
                    // 降级方案：使用传统方法
                    fallbackCopy(textToCopy);
                });
            } else {
                // 降级方案
                fallbackCopy(textToCopy);
            }
        });
    });
}

function fallbackCopy(text) {
    const textArea = document.createElement('textarea');
    textArea.value = text;
    textArea.style.position = 'fixed';
    textArea.style.opacity = '0';
    document.body.appendChild(textArea);
    textArea.select();
    
    try {
        document.execCommand('copy');
        showToast(currentLang === 'cn' ? '复制成功！' : 'Copied successfully!');
    } catch (err) {
        showToast(currentLang === 'cn' ? '复制失败，请手动复制' : 'Copy failed, please copy manually');
    }
    
    document.body.removeChild(textArea);
}

function showToast(message) {
    const toast = document.getElementById('toast');
    if (toast) {
        toast.textContent = message;
        toast.classList.add('show');
        
        setTimeout(() => {
            toast.classList.remove('show');
        }, 3000);
    }
}

// ===== 回到顶部功能 =====
function initBackToTop() {
    const backToTopBtn = document.getElementById('backToTop');
    
    if (!backToTopBtn) return;
    
    // 监听滚动事件
    window.addEventListener('scroll', function() {
        if (window.pageYOffset > 300) {
            backToTopBtn.classList.add('show');
        } else {
            backToTopBtn.classList.remove('show');
        }
    });
    
    // 点击回到顶部
    backToTopBtn.addEventListener('click', function() {
        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    });
}

// ===== 移动端菜单 =====
function initMobileMenu() {
    const mobileMenuBtn = document.getElementById('mobileMenuBtn');
    const mobileMenu = document.getElementById('mobileMenu');
    const mobileNavLinks = document.querySelectorAll('.mobile-nav-link');
    const mobileLangButtons = mobileMenu.querySelectorAll('.lang-btn');
    
    if (!mobileMenuBtn || !mobileMenu) return;
    
    // 切换菜单显示/隐藏
    mobileMenuBtn.addEventListener('click', function() {
        mobileMenu.classList.toggle('active');
        this.classList.toggle('active');
    });
    
    // 点击菜单项后关闭菜单
    mobileNavLinks.forEach(link => {
        link.addEventListener('click', function() {
            mobileMenu.classList.remove('active');
            mobileMenuBtn.classList.remove('active');
        });
    });
    
    // 移动端语言切换按钮
    mobileLangButtons.forEach(btn => {
        btn.addEventListener('click', function() {
            const lang = this.getAttribute('data-lang');
            if (lang !== currentLang) {
                switchLanguage(lang, true);
            }
        });
    });
    
    // 点击外部关闭菜单
    document.addEventListener('click', function(e) {
        if (!mobileMenu.contains(e.target) && !mobileMenuBtn.contains(e.target)) {
            mobileMenu.classList.remove('active');
            mobileMenuBtn.classList.remove('active');
        }
    });
}

// ===== 技能条动画 =====
function initSkillBars() {
    const skillBars = document.querySelectorAll('.skill-progress');
    
    // 使用Intersection Observer来检测技能区域是否进入视口
    const skillsSection = document.getElementById('skills');
    if (!skillsSection) return;
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                skillBars.forEach(bar => {
                    const width = bar.getAttribute('data-width');
                    if (width) {
                        setTimeout(() => {
                            bar.style.width = width + '%';
                        }, 100);
                    }
                });
                observer.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.2
    });
    
    observer.observe(skillsSection);
}

// ===== 导航栏高亮当前浏览模块 =====
function initNavHighlight() {
    const sections = document.querySelectorAll('.section, .hero-section, .footer');
    const navLinks = document.querySelectorAll('.nav-link, .mobile-nav-link');
    
    function updateActiveNav() {
        let current = '';
        
        sections.forEach(section => {
            const sectionTop = section.offsetTop;
            const sectionHeight = section.clientHeight;
            if (window.pageYOffset >= sectionTop - 100) {
                current = section.getAttribute('id');
            }
        });
        
        navLinks.forEach(link => {
            link.classList.remove('active');
            const href = link.getAttribute('href');
            if (href === '#' + current || (current === 'home' && href === '#home')) {
                link.classList.add('active');
            }
        });
    }
    
    // 监听滚动事件
    window.addEventListener('scroll', updateActiveNav);
    
    // 初始调用
    updateActiveNav();
}

// ===== 导航链接平滑滚动 =====
function initNavLinks() {
    const navLinks = document.querySelectorAll('a[href^="#"]');
    
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            
            const targetId = this.getAttribute('href').substring(1);
            const targetElement = document.getElementById(targetId);
            
            if (targetElement) {
                const navBarHeight = document.querySelector('.nav-bar').offsetHeight;
                const targetPosition = targetElement.offsetTop - navBarHeight;
                
                window.scrollTo({
                    top: targetPosition,
                    behavior: 'smooth'
                });
            }
        });
    });
}

// ===== 联系表单（EmailJS） =====
function initContactForm() {
    const form = document.getElementById('contact-form');
    if (!form || typeof emailjs === 'undefined') return;

    form.addEventListener('submit', function(e) {
        e.preventDefault();

        const submitBtn = form.querySelector('.form-submit');
        const name = (form.querySelector('#name') || {}).value || '';
        const email = (form.querySelector('#email') || {}).value || '';
        const title = (form.querySelector('#title') || {}).value || '';
        const message = (form.querySelector('#message') || {}).value || '';
        const time = (form.querySelector('#time') || {}).value || '未指定';

        if (!name.trim() || !email.trim() || !title.trim() || !message.trim()) {
            showToast(currentLang === 'cn' ? '请填写姓名、邮箱、主题和消息' : 'Please fill in name, email, subject and message');
            return;
        }

        const timeVal = time.trim() || '未指定';
        // 邮件正文开头自动带上联系信息，方便收件人直接回复
        const contactBlock = currentLang === 'cn'
            ? '【联系信息】\n姓名：' + name.trim() + '\n邮箱：' + email.trim() + '\n首选时间：' + timeVal + '\n\n【消息内容】\n'
            : '[Contact]\nName: ' + name.trim() + '\nEmail: ' + email.trim() + '\nPreferred time: ' + timeVal + '\n\n[Message]\n';
        const messageFull = contactBlock + message.trim();

        const emailParams = {
            name: name.trim(),
            email: email.trim(),
            title: title.trim(),
            message: messageFull,
            time: timeVal
        };

        if (submitBtn) {
            submitBtn.disabled = true;
            submitBtn.querySelector('span').textContent = currentLang === 'cn' ? '发送中...' : 'Sending...';
        }

        const serviceID = 'service_r7z6ckt';
        const templateID = 'template_ff7258i';

        emailjs.send(serviceID, templateID, emailParams)
            .then(function(response) {
                console.log('EmailJS SUCCESS', response.status, response.text);
                showToast(currentLang === 'cn' ? '消息已发送，我会尽快回复！' : 'Message sent! I will reply soon.');
                form.reset();
            })
            .catch(function(err) {
                console.error('EmailJS FAILED', err);
                const errMsg = (err && err.text) ? err.text : (err && err.message) ? err.message : String(err);
                showToast(currentLang === 'cn' ? '发送失败：' + errMsg : 'Send failed: ' + errMsg);
            })
            .finally(function() {
                if (submitBtn) {
                    submitBtn.disabled = false;
                    submitBtn.querySelector('span').textContent = currentLang === 'cn' ? '发送消息' : 'Send Message';
                }
            });
    });
}

// ===== 五种语言打招呼音频：仅点击播放，不自动播放 =====
function initLanguageGreeting() {
    var currentAudio = null;

    document.querySelectorAll('.skill-item.lang-has-audio').forEach(function (el) {
        el.addEventListener('click', function (e) {
            var src = el.getAttribute('data-audio');
            if (!src) return;

            if (currentAudio && !currentAudio.paused) {
                currentAudio.pause();
                currentAudio.currentTime = 0;
            }

            var audio = new Audio(src);
            currentAudio = audio;
            audio.play().catch(function (err) {
                console.warn('Language greeting play failed', err);
            });
            audio.onended = function () {
                if (currentAudio === audio) currentAudio = null;
            };
        });
    });
}
