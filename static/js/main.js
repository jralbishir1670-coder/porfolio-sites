document.addEventListener("DOMContentLoaded", () => {
  initMobileMenu();
  initScrollReveal();
  initCarousel();
  initFormValidation();
});

// Mobile Menu Toggle
function initMobileMenu() {
  const btn = document.getElementById("mobile-menu-btn");
  const menu = document.getElementById("mobile-menu");

  if (btn && menu) {
    btn.addEventListener("click", () => {
      menu.classList.toggle("hidden");
      // Animate icon
      const icon = btn.querySelector("i");
      if (menu.classList.contains("hidden")) {
        icon.classList.remove("fa-times");
        icon.classList.add("fa-bars");
      } else {
        icon.classList.remove("fa-bars");
        icon.classList.add("fa-times");
      }
    });

    // Close menu when clicking a link
    menu.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => {
        menu.classList.add("hidden");
        btn.querySelector("i").classList.remove("fa-times");
        btn.querySelector("i").classList.add("fa-bars");
      });
    });
  }
}

// Scroll Reveal Animation
function initScrollReveal() {
  const reveals = document.querySelectorAll(".reveal");

  const revealOnScroll = () => {
    const windowHeight = window.innerHeight;
    const elementVisible = 150;

    reveals.forEach((reveal) => {
      const elementTop = reveal.getBoundingClientRect().top;
      if (elementTop < windowHeight - elementVisible) {
        reveal.classList.add("active");
      }
    });
  };

  window.addEventListener("scroll", revealOnScroll);
  // Trigger once on load
  revealOnScroll();
}

// Enhanced Project Carousel with Auto-play and Touch Support
function initCarousel() {
  const track = document.querySelector(".carousel-track");
  const prevBtn = document.getElementById("prev-btn");
  const nextBtn = document.getElementById("next-btn");

  if (!track || !prevBtn || !nextBtn) return;

  let currentIndex = 0;
  const cards = document.querySelectorAll(".carousel-card");
  let autoPlayInterval;
  let touchStartX = 0;
  let touchEndX = 0;

  if (cards.length === 0) return;

  // Get items per view based on viewport
  const getItemsPerView = () => {
    if (window.innerWidth >= 1024) return 3;
    if (window.innerWidth >= 768) return 2;
    return 1;
  };

  const updateCarousel = () => {
    const itemsPerView = getItemsPerView();
    const card = cards[0];
    if (!card) return;

    const style = window.getComputedStyle(track);
    const gap = parseFloat(style.gap) || 0;
    const itemWidth = card.offsetWidth + gap;

    track.style.transform = `translateX(-${currentIndex * itemWidth}px)`;

    // Button states
    prevBtn.disabled = currentIndex === 0;
    prevBtn.style.opacity = currentIndex === 0 ? "0.5" : "1";
    prevBtn.style.cursor = currentIndex === 0 ? "not-allowed" : "pointer";

    const maxIndex = Math.max(0, cards.length - itemsPerView);
    nextBtn.disabled = currentIndex >= maxIndex;
    nextBtn.style.opacity = currentIndex >= maxIndex ? "0.5" : "1";
    nextBtn.style.cursor = currentIndex >= maxIndex ? "not-allowed" : "pointer";
  };

  const goToNext = () => {
    const itemsPerView = getItemsPerView();
    const maxIndex = Math.max(0, cards.length - itemsPerView);
    if (currentIndex < maxIndex) {
      currentIndex++;
      updateCarousel();
    } else {
      // Loop back to start
      currentIndex = 0;
      updateCarousel();
    }
  };

  const goToPrev = () => {
    if (currentIndex > 0) {
      currentIndex--;
      updateCarousel();
    } else {
      // Loop to end
      const itemsPerView = getItemsPerView();
      currentIndex = Math.max(0, cards.length - itemsPerView);
      updateCarousel();
    }
  };

  // Button click handlers
  nextBtn.addEventListener("click", () => {
    goToNext();
    resetAutoPlay();
  });

  prevBtn.addEventListener("click", () => {
    goToPrev();
    resetAutoPlay();
  });

  // Touch/Swipe support
  track.addEventListener("touchstart", (e) => {
    touchStartX = e.changedTouches[0].screenX;
  });

  track.addEventListener("touchend", (e) => {
    touchEndX = e.changedTouches[0].screenX;
    handleSwipe();
  });

  const handleSwipe = () => {
    const swipeThreshold = 50;
    if (touchStartX - touchEndX > swipeThreshold) {
      // Swipe left - go to next
      goToNext();
      resetAutoPlay();
    } else if (touchEndX - touchStartX > swipeThreshold) {
      // Swipe right - go to previous
      goToPrev();
      resetAutoPlay();
    }
  };

  // Auto-play functionality
  const startAutoPlay = () => {
    autoPlayInterval = setInterval(() => {
      goToNext();
    }, 5000); // Change slide every 5 seconds
  };

  const stopAutoPlay = () => {
    if (autoPlayInterval) {
      clearInterval(autoPlayInterval);
    }
  };

  const resetAutoPlay = () => {
    stopAutoPlay();
    startAutoPlay();
  };

  // Pause auto-play on hover
  track.addEventListener("mouseenter", stopAutoPlay);
  track.addEventListener("mouseleave", startAutoPlay);

  // Handle resize
  window.addEventListener("resize", () => {
    const itemsPerView = getItemsPerView();
    const maxIndex = Math.max(0, cards.length - itemsPerView);
    if (currentIndex > maxIndex) {
      currentIndex = maxIndex;
    }
    updateCarousel();
  });

  // Keyboard navigation
  document.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft") {
      goToPrev();
      resetAutoPlay();
    } else if (e.key === "ArrowRight") {
      goToNext();
      resetAutoPlay();
    }
  });

  // Initial setup
  setTimeout(() => {
    updateCarousel();
    startAutoPlay();
  }, 100);
}

// Form Validation & Interaction
function initFormValidation() {
  const form = document.querySelector("form");
  if (!form) return;

  const inputs = form.querySelectorAll("input, textarea");

  inputs.forEach((input) => {
    // Floating label effect or border highlight
    input.addEventListener("focus", () => {
      input.parentElement.classList.add("focused");
    });

    input.addEventListener("blur", () => {
      if (!input.value) {
        input.parentElement.classList.remove("focused");
      }
    });

    // Real-time validation (simple example)
    input.addEventListener("input", () => {
      if (input.checkValidity()) {
        input.classList.remove("border-red-500");
        input.classList.add("border-green-500");
      } else {
        input.classList.remove("border-green-500");
        input.classList.add("border-red-500");
      }
    });
  });
}
