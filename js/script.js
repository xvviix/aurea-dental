/**
 * Auréa Dental — Interactive behaviour
 */
document.addEventListener("DOMContentLoaded", () => {

  // ── DOM refs ─────────────────────────────────────
  const navbar    = document.getElementById("navbar");
  const navToggle = document.getElementById("navToggle");
  const navLinks  = document.getElementById("navLinks");
  const hero      = document.getElementById("hero");
  const testimonialsEl = document.getElementById("testimonials");

  // ── Navbar scroll effect ─────────────────────────
  let lastScroll = 0;
  const handleScroll = () => {
    const y = window.scrollY;
    if (y > 40) {
      navbar.classList.add("scrolled");
    } else {
      navbar.classList.remove("scrolled");
    }

    // Active nav link based on scroll position
    const sections = navbar.querySelectorAll("[data-nav]");
    if (!sections.length) return;
    let current = "";
    sections.forEach(link => {
      const targetId = link.getAttribute("href").slice(1);
      const target   = document.getElementById(targetId);
      if (!target) return;
      const top    = target.getBoundingClientRect().top;
      const offset = 150;
      if (top - offset <= 0) {
        current = targetId;
      }
    });
    sections.forEach(link => {
      link.classList.toggle("active", link.getAttribute("href") === "#" + current);
    });

    lastScroll = y;
  };

  let scrollTicking = false;
  window.addEventListener("scroll", () => {
    if (!scrollTicking) {
      requestAnimationFrame(() => {
        handleScroll();
        scrollTicking = false;
      });
      scrollTicking = true;
    }
  }, { passive: true });
  handleScroll();

  // ── Mobile nav toggle ────────────────────────────
  navToggle.addEventListener("click", () => {
    const isOpen = navToggle.classList.toggle("open");
    navLinks.classList.toggle("open", isOpen);
    navToggle.setAttribute("aria-expanded", String(isOpen));
  });

  // Close mobile nav on link click
  navLinks.querySelectorAll("a").forEach(link => {
    link.addEventListener("click", () => {
      navToggle.classList.remove("open");
      navLinks.classList.remove("open");
      navToggle.setAttribute("aria-expanded", "false");
    });
  });

  // ── Smooth scroll for anchor links ───────────────
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener("click", (e) => {
      const href = anchor.getAttribute("href");
      if (href === "#") return;
      const target = document.querySelector(href);
      if (!target) return;
      e.preventDefault();
      const offset = parseInt(getComputedStyle(document.documentElement)
        .getPropertyValue("--nav-height")) + 16;
      const top = target.getBoundingClientRect().top + window.scrollY - offset;
      window.scrollTo({ top, behavior: "smooth" });
    });
  });

  // ── Counter animation ────────────────────────────
  const statValues = document.querySelectorAll("[data-count]");
  let countersStarted = false;

  const startCounters = () => {
    if (countersStarted) return;
    countersStarted = true;
    statValues.forEach(el => {
      const target = parseInt(el.getAttribute("data-count"), 10);
      const duration = Math.max(1200, target * 8);
      const start   = performance.now();

      const update = (now) => {
        const elapsed  = now - start;
        const progress = Math.min(elapsed / duration, 1);
        // easeOutExpo
        const eased = progress === 1
          ? 1
          : 1 - Math.pow(2, -10 * progress);
        const current = Math.round(eased * target);

        if (target >= 1000) {
          el.textContent = current.toLocaleString("en-US");
        } else {
          el.textContent = current;
        }

        if (progress < 1) {
          requestAnimationFrame(update);
        } else {
          if (target >= 1000) {
            el.textContent = target.toLocaleString("en-US");
          } else {
            el.textContent = target;
          }
        }
      };
      requestAnimationFrame(update);
    });
  };

  // ── Intersection Observer: reveal animations ─────
  const revealEls = document.querySelectorAll(".reveal");
  const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add("visible");
        revealObserver.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
  revealEls.forEach(el => revealObserver.observe(el));

  // ── Hero counter observer ────────────────────────
  const heroObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        startCounters();
        heroObserver.unobserve(entry.target);
      }
    });
  }, { threshold: 0.3 });
  heroObserver.observe(hero);

  // ── Testimonials carousel ────────────────────────
  const testimonialCards = testimonialsEl.querySelectorAll(".testimonial-card");
  const testimonialDots  = testimonialsEl.querySelectorAll(".testimonial-dot");
  let currentIdx = 0;
  let autoTimer  = null;
  const AUTO_DELAY = 6000;

  const showTestimonial = (idx) => {
    currentIdx = (idx + testimonialCards.length) % testimonialCards.length;
    testimonialCards.forEach((card, i) => {
      card.classList.toggle("active", i === currentIdx);
    });
    testimonialDots.forEach((dot, i) => {
      dot.classList.toggle("active", i === currentIdx);
    });
    // Restart auto-advance
    resetAutoAdvance();
  };

  testimonialDots.forEach(dot => {
    dot.addEventListener("click", () => {
      showTestimonial(parseInt(dot.getAttribute("data-dot"), 10));
    });
  });

  const resetAutoAdvance = () => {
    if (autoTimer) clearTimeout(autoTimer);
    autoTimer = setTimeout(() => {
      showTestimonial(currentIdx + 1);
    }, AUTO_DELAY);
  };

  // Pause auto-advance on hover
  testimonialsEl.addEventListener("mouseenter", () => {
    if (autoTimer) clearTimeout(autoTimer);
  });
  testimonialsEl.addEventListener("mouseleave", resetAutoAdvance);

  // Keyboard navigation
  testimonialsEl.addEventListener("keydown", (e) => {
    if (e.key === "ArrowRight" || e.key === "ArrowDown") {
      e.preventDefault();
      showTestimonial(currentIdx + 1);
    } else if (e.key === "ArrowLeft" || e.key === "ArrowUp") {
      e.preventDefault();
      showTestimonial(currentIdx - 1);
    }
  });

  // Start auto-advance
  resetAutoAdvance();

  // ── Service card staggered reveal ────────────────
  const serviceCards = document.querySelectorAll("[data-service]");
  const serviceObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add("visible");
        serviceObserver.unobserve(entry.target);
      }
    });
  }, { threshold: 0.08 });
  serviceCards.forEach((card, i) => {
    card.style.transitionDelay = `${i * 0.06}s`;
    serviceObserver.observe(card);
  });

  // ── Team card staggered reveal ───────────────────
  const teamCards = document.querySelectorAll("[data-team]");
  const teamObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add("visible");
        teamObserver.unobserve(entry.target);
      }
    });
  }, { threshold: 0.08 });
  teamCards.forEach((card, i) => {
    card.style.transitionDelay = `${i * 0.08}s`;
    teamObserver.observe(card);
  });

  // ── Parallax hero media (subtle) ─────────────────
  let ticking = false;
  window.addEventListener("scroll", () => {
    if (!ticking) {
      requestAnimationFrame(() => {
        const y  = window.scrollY;
        const maxScroll = hero.offsetHeight - window.innerHeight;
        const progress = Math.max(0, Math.min(y / (maxScroll || 1), 1));
        const media = hero.querySelector(".hero-media");
        if (media) {
          media.style.transform = `translateY(${progress * 30}px)`;
        }
        ticking = false;
      });
      ticking = true;
    }
  }, { passive: true });

  console.log("✨ Auréa Dental — site ready");
});
