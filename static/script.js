// Navbar and Page Navigation
document.addEventListener('DOMContentLoaded', function() {
    const navLinks = document.querySelectorAll('.nav-link');
    const pageContents = document.querySelectorAll('.page-content');

    // Handle page switching
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            if (this.dataset.page) {
                e.preventDefault();
                
                const targetPage = this.dataset.page;
                
                // Remove active class from all links
                navLinks.forEach(l => l.classList.remove('active'));
                // Add active class to clicked link
                this.classList.add('active');
                
                // Hide all pages
                pageContents.forEach(page => page.classList.remove('active'));
                // Show target page
                document.getElementById(targetPage).classList.add('active');
            }
        });
    });

    // Hamburger menu (for mobile)
    const hamburger = document.querySelector('.hamburger');
    const navMenu = document.querySelector('.nav-menu');
    
    if (hamburger) {
        hamburger.addEventListener('click', function() {
            navMenu.classList.toggle('active');
            hamburger.classList.toggle('active');
        });

        // Close menu when link is clicked
        navLinks.forEach(link => {
            link.addEventListener('click', function() {
                navMenu.classList.remove('active');
                hamburger.classList.remove('active');
            });
        });
    }
});

// Form handling
const form = document.getElementById("form");
const btn = document.getElementById("btn");

if (form) {
    form.addEventListener("submit", function () {
        btn.classList.add("loading");
        btn.innerHTML = '<span>Checking...</span>';
    });
}

// UTR validation
const utrInput = document.getElementById("utr");
if (utrInput) {
    utrInput.addEventListener("input", function () {
        const value = this.value;

        if (value && !value.match(/^[A-Za-z0-9]+$/)) {
            this.style.borderColor = "rgba(255, 107, 107, 0.5)";
        } else {
            this.style.borderColor = "rgba(255, 255, 255, 0.1)";
        }
    });
}

// File upload handler
const fileInput = document.getElementById('fileInput');
if (fileInput) {
    fileInput.addEventListener('change', function(e) {
        const file = e.target.files[0];
        if (file) {
            // Show progress
            document.getElementById('uploadProgress').style.display = 'block';
            
            // Simulate upload progress
            let progress = 0;
            const interval = setInterval(() => {
                progress += Math.random() * 30;
                if (progress >= 100) {
                    progress = 100;
                    clearInterval(interval);
                    setTimeout(() => {
                        alert('File uploaded successfully: ' + file.name);
                        document.getElementById('uploadProgress').style.display = 'none';
                    }, 500);
                }
                document.getElementById('progressBar').style.width = progress + '%';
            }, 300);
        }
    });

    // Drag and drop
    const uploadBox = document.querySelector('.upload-box');
    if (uploadBox) {
        uploadBox.addEventListener('dragover', (e) => {
            e.preventDefault();
            uploadBox.style.borderColor = 'rgba(0, 198, 255, 0.8)';
            uploadBox.style.background = 'rgba(0, 198, 255, 0.1)';
        });

        uploadBox.addEventListener('dragleave', () => {
            uploadBox.style.borderColor = 'rgba(0, 198, 255, 0.3)';
            uploadBox.style.background = 'rgba(255, 255, 255, 0.08)';
        });

        uploadBox.addEventListener('drop', (e) => {
            e.preventDefault();
            uploadBox.style.borderColor = 'rgba(0, 198, 255, 0.3)';
            uploadBox.style.background = 'rgba(255, 255, 255, 0.08)';
            
            const files = e.dataTransfer.files;
            if (files.length > 0) {
                fileInput.files = files;
                const event = new Event('change', { bubbles: true });
                fileInput.dispatchEvent(event);
            }
        });
    }
}

// Smooth scroll behavior
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        const href = this.getAttribute('href');
        if (href !== '#' && !this.dataset.page) {
            e.preventDefault();
            const target = document.querySelector(href);
            if (target) {
                target.scrollIntoView({ behavior: 'smooth' });
            }
        }
    });
});

// Add animation on scroll (optional)
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -100px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observe stat cards
document.querySelectorAll('.stat-card').forEach(card => {
    card.style.opacity = '0';
    card.style.transform = 'translateY(20px)';
    observer.observe(card);
});

// Add ripple effect to buttons
function createRipple(event) {
    const button = event.currentTarget;
    const ripple = document.createElement('span');
    
    const rect = button.getBoundingClientRect();
    const size = Math.max(rect.width, rect.height);
    const x = event.clientX - rect.left - size / 2;
    const y = event.clientY - rect.top - size / 2;
    
    ripple.style.width = ripple.style.height = size + 'px';
    ripple.style.left = x + 'px';
    ripple.style.top = y + 'px';
    ripple.classList.add('ripple');
    
    button.appendChild(ripple);
    
    setTimeout(() => ripple.remove(), 600);
}

document.querySelectorAll('button, .nav-link').forEach(button => {
    button.addEventListener('click', createRipple);
});