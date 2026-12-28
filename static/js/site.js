document.addEventListener("DOMContentLoaded", function () {
  const printButton = document.querySelector("[data-print-ticket]");
  if (printButton) {
    printButton.addEventListener("click", function () {
      window.print();
    });
  }

  const nav = document.getElementById("site-nav");
  const menuToggle = document.getElementById("menu-toggle");

  if (nav && menuToggle) {
    menuToggle.addEventListener("click", function () {
      const isOpen = nav.classList.toggle("is-open");
      menuToggle.setAttribute("aria-expanded", String(isOpen));
    });

    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) {
        nav.classList.remove("is-open");
        menuToggle.setAttribute("aria-expanded", "false");
      }
    });
  }

  const alertsToggle = document.getElementById("alerts-toggle");
  const alertsPanel = document.getElementById("alerts-panel");
  const alertsClose = document.getElementById("alerts-close");

  function closeAlerts(restoreFocus) {
    if (!alertsPanel || !alertsToggle) return;
    alertsPanel.hidden = true;
    alertsToggle.setAttribute("aria-expanded", "false");
    if (restoreFocus) alertsToggle.focus();
  }

  if (alertsToggle && alertsPanel) {
    alertsToggle.addEventListener("click", function () {
      const willOpen = alertsPanel.hidden;
      alertsPanel.hidden = !willOpen;
      alertsToggle.setAttribute("aria-expanded", String(willOpen));
      if (willOpen && alertsClose) alertsClose.focus();
    });

    if (alertsClose) {
      alertsClose.addEventListener("click", function () {
        closeAlerts(true);
      });
    }

    document.addEventListener("click", function (event) {
      if (
        !alertsPanel.hidden &&
        !alertsPanel.contains(event.target) &&
        !alertsToggle.contains(event.target)
      ) {
        closeAlerts(false);
      }
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && !alertsPanel.hidden) closeAlerts(true);
    });
  }

  const slides = Array.from(document.querySelectorAll(".hero-slide"));
  const slideButtons = Array.from(document.querySelectorAll("[data-hero-slide]"));
  const directionButtons = Array.from(document.querySelectorAll("[data-hero-direction]"));

  if (slides.length > 1) {
    let activeSlide = 0;
    let rotationTimer;

    function showSlide(index) {
      activeSlide = (index + slides.length) % slides.length;
      slides.forEach(function (slide, position) {
        const isActive = position === activeSlide;
        slide.hidden = !isActive;
        slide.classList.toggle("is-active", isActive);
        slide.setAttribute("aria-hidden", String(!isActive));
      });
      slideButtons.forEach(function (button, position) {
        button.setAttribute("aria-pressed", String(position === activeSlide));
      });
    }

    function stopRotation() {
      window.clearInterval(rotationTimer);
    }

    function startRotation() {
      stopRotation();
      if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
        rotationTimer = window.setInterval(function () {
          showSlide(activeSlide + 1);
        }, 7000);
      }
    }

    slideButtons.forEach(function (button) {
      button.addEventListener("click", function () {
        showSlide(Number(button.dataset.heroSlide));
        startRotation();
      });
    });

    directionButtons.forEach(function (button) {
      button.addEventListener("click", function () {
        showSlide(activeSlide + Number(button.dataset.heroDirection));
        startRotation();
      });
    });

    const hero = document.querySelector(".hero");
    if (hero) {
      hero.addEventListener("mouseenter", stopRotation);
      hero.addEventListener("mouseleave", startRotation);
      hero.addEventListener("focusin", stopRotation);
      hero.addEventListener("focusout", function (event) {
        if (!hero.contains(event.relatedTarget)) startRotation();
      });
    }

    showSlide(activeSlide);
    startRotation();
  }

  const popover = document.getElementById("preview-popover");
  const popoverClose = document.getElementById("popover-close");

  if (popover) {
    const showPopover = window.setTimeout(function () {
      popover.hidden = false;
    }, 3500);

    if (popoverClose) {
      popoverClose.addEventListener("click", function () {
        window.clearTimeout(showPopover);
        popover.hidden = true;
      });
    }

    popover.addEventListener("click", function (event) {
      if (event.target.closest("a")) popover.hidden = true;
    });
  }
});
