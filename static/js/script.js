// Mobile Navigation Toggle
const hamburger = document.querySelector('.hamburger');
const navLinks = document.querySelector('.nav-links');

hamburger.addEventListener('click', () => {
    navLinks.classList.toggle('active');
    hamburger.classList.toggle('active');
});

// Close mobile menu when clicking a link
document.querySelectorAll('.nav-links a').forEach(link => {
    link.addEventListener('click', () => {
        navLinks.classList.remove('active');
        hamburger.classList.remove('active');
    });
});

// Navbar scroll effect
window.addEventListener('scroll', () => {
    const navbar = document.querySelector('.navbar');
    if (window.scrollY > 50) {
        navbar.style.padding = '10px 0';
        navbar.style.boxShadow = '0 2px 20px rgba(0, 0, 0, 0.3)';
    } else {
        navbar.style.padding = '15px 0';
        navbar.style.boxShadow = 'none';
    }
});

// Active nav link on scroll
const sections = document.querySelectorAll('section[id]');
const navItems = document.querySelectorAll('.nav-links a');

window.addEventListener('scroll', () => {
    let current = '';
    
    sections.forEach(section => {
        const sectionTop = section.offsetTop;
        const sectionHeight = section.clientHeight;
        
        if (window.scrollY >= sectionTop - 200) {
            current = section.getAttribute('id');
        }
    });
    
    navItems.forEach(item => {
        item.classList.remove('active');
        if (item.getAttribute('href') === `#${current}`) {
            item.classList.add('active');
        }
    });
});

// Typing Effect for Title
const typingText = document.querySelector('.typing-text');
let roles = [];

if (typingText?.dataset.roles) {
    try {
        roles = JSON.parse(typingText.dataset.roles);
    } catch (error) {
        console.error('Unable to load hero roles:', error);
    }
}

let roleIndex = 0;
let charIndex = 0;
let isDeleting = false;
let typingDelay = 100;

function typeRole() {
    if (!roles.length) return;

    const currentRole = roles[roleIndex];
    
    if (isDeleting) {
        typingText.textContent = currentRole.substring(0, charIndex - 1);
        charIndex--;
        typingDelay = 50;
    } else {
        typingText.textContent = currentRole.substring(0, charIndex + 1);
        charIndex++;
        typingDelay = 100;
    }
    
    if (!isDeleting && charIndex === currentRole.length) {
        isDeleting = true;
        typingDelay = 2000; // Pause at end
    } else if (isDeleting && charIndex === 0) {
        isDeleting = false;
        roleIndex = (roleIndex + 1) % roles.length;
        typingDelay = 500; // Pause before new word
    }
    
    setTimeout(typeRole, typingDelay);
}

// Start typing effect
setTimeout(typeRole, 1000);

// Smooth reveal animation on scroll
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Apply animation to elements
document.querySelectorAll('.timeline-item, .project-card, .skill-category, .stat-item, .education-card, .value-card').forEach(el => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(30px)';
    el.style.transition = 'all 0.6s ease';
    observer.observe(el);
});

// Stagger animation for value cards
document.querySelectorAll('.value-card').forEach((card, index) => {
    card.style.transitionDelay = `${index * 0.1}s`;
});

// Counter animation for stats
const animateCounter = (element, target) => {
    let current = 0;
    const increment = target / 50;
    const timer = setInterval(() => {
        current += increment;
        if (current >= target) {
            element.textContent = target + (element.dataset.suffix || '');
            clearInterval(timer);
        } else {
            element.textContent = Math.floor(current) + (element.dataset.suffix || '');
        }
    }, 30);
};

// Observe stat items for counter animation
const statObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting && !entry.target.classList.contains('animated')) {
            entry.target.classList.add('animated');
            const h3 = entry.target.querySelector('h3');
            if (h3) {
                const value = parseFloat(h3.textContent);
                if (!isNaN(value)) {
                    h3.dataset.suffix = h3.textContent.replace(/[\d.]/g, '');
                    animateCounter(h3, value);
                }
            }
        }
    });
}, { threshold: 0.5 });

document.querySelectorAll('.stat-item').forEach(stat => {
    statObserver.observe(stat);
});

// Particle Effect for Hero (Simple version)
function createParticle() {
    const particles = document.getElementById('particles');
    if (!particles) return;
    
    const particle = document.createElement('div');
    particle.style.cssText = `
        position: absolute;
        width: 4px;
        height: 4px;
        background: rgba(99, 102, 241, 0.5);
        border-radius: 50%;
        left: ${Math.random() * 100}%;
        top: 100%;
        animation: rise ${5 + Math.random() * 5}s linear forwards;
    `;
    particles.appendChild(particle);
    
    setTimeout(() => particle.remove(), 10000);
}

// Create particles periodically
setInterval(createParticle, 300);

// Add rise animation dynamically
const style = document.createElement('style');
style.textContent = `
    @keyframes rise {
        to {
            top: -10%;
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// Console Easter Egg
console.log('%c👋 Hello, Recruiter!', 'font-size: 24px; font-weight: bold; color: #6366f1;');
console.log('%c✨ Looking for a talented engineer? You found one!', 'font-size: 14px; color: #0ea5e9;');
console.log('%c📧 Reach out: rakeshnakka9999@gmail.com', 'font-size: 12px; color: #22c55e;');
console.log('%c🔗 LinkedIn: linkedin.com/in/rakesh-nakka', 'font-size: 12px; color: #94a3b8;');

// Explicit smooth scrolling for internal links inside the Streamlit iframe.
document.querySelectorAll('a[href^="#"]').forEach(link => {
    link.addEventListener('click', event => {
        const targetId = link.getAttribute('href');
        if (!targetId || targetId === '#') return;

        const target = document.querySelector(targetId);
        if (!target) return;

        event.preventDefault();
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });

        if (window.history && window.history.replaceState) {
            window.history.replaceState(null, '', targetId);
        }
    });
});
