document.addEventListener("DOMContentLoaded", function () {
  const tripOptions = document.querySelectorAll('input[name="trip_type"]');
  const multiCitySegments = document.getElementById("multi-city-segments");
  const returnField = document.querySelector('input[name="return_date"]');
  const departureField = document.querySelector('input[name="departure_date"]');

  function updateTripFields() {
    const selected = document.querySelector('input[name="trip_type"]:checked');
    const isMultiCity = selected && selected.value === "multicity";
    const isOneWay = selected && selected.value === "oneway";
    if (multiCitySegments) multiCitySegments.hidden = !isMultiCity;
    if (returnField) {
      returnField.disabled = isOneWay || isMultiCity;
      const returnContainer = returnField.closest(".field");
      if (returnContainer) {
        returnContainer.hidden = isOneWay || isMultiCity;
      }
    }
    if (departureField) {
      departureField.closest(".field").querySelector("label").textContent =
        isMultiCity ? "First flight" : "Departure";
    }
  }

  tripOptions.forEach(function (option) {
    option.addEventListener("change", updateTripFields);
  });
  updateTripFields();

  const airportInputs = [
    {
      prefix: "origin",
      input: document.querySelector("#id_origin_city"),
      country: document.querySelector("#id_origin_country"),
      code: document.querySelector("#id_origin_airport_code"),
      name: document.querySelector("#id_origin_airport_name"),
    },
    {
      prefix: "destination",
      input: document.querySelector("#id_destination_city"),
      country: document.querySelector("#id_destination_country"),
      code: document.querySelector("#id_destination_airport_code"),
      name: document.querySelector("#id_destination_airport_name"),
    },
  ].filter(function (item) {
    return item.input && item.country && item.code && item.name;
  });

  airportInputs.forEach(function (item) {
    const suggestions = document.querySelector(
      '[data-airport-suggestions="' + item.prefix + '"]'
    );
    let requestId = 0;
    let timer;

    function closeSuggestions() {
      if (suggestions) suggestions.hidden = true;
    }

    function selectAirport(airport) {
      item.input.value = airport.city || airport.name;
      item.code.value = airport.code;
      item.name.value = airport.name;
      item.country.value = airport.country;
      closeSuggestions();
    }

    if (!suggestions) return;

    item.input.setAttribute("autocomplete", "off");
    item.input.setAttribute("aria-autocomplete", "list");
    item.input.setAttribute("aria-controls", suggestions.id || "airport-" + item.prefix);
    suggestions.id = "airport-" + item.prefix;

    item.input.addEventListener("input", function () {
      const query = item.input.value.trim();
      item.code.value = "";
      item.name.value = "";
      window.clearTimeout(timer);
      requestId += 1;
      const currentRequest = requestId;
      if (query.length < 2) {
        closeSuggestions();
        return;
      }

      suggestions.hidden = false;
      suggestions.innerHTML = '<div class="airport-loading">Searching worldwide airports...</div>';
      timer = window.setTimeout(function () {
        fetch("/api/airports/?q=" + encodeURIComponent(query))
          .then(function (response) {
            if (!response.ok) throw new Error("Airport search failed");
            return response.json();
          })
          .then(function (airports) {
            if (currentRequest !== requestId) return;
            suggestions.innerHTML = "";
            if (!airports.length) {
              suggestions.innerHTML = '<div class="airport-loading">No matching airport found.</div>';
              return;
            }
            airports.forEach(function (airport) {
              const button = document.createElement("button");
              button.type = "button";
              button.className = "airport-option";
              button.setAttribute("role", "option");
              button.innerHTML =
                "<span><strong></strong><small></small></span><code></code>";
              button.querySelector("strong").textContent =
                airport.city + ", " + airport.country;
              button.querySelector("small").textContent = airport.name;
              button.querySelector("code").textContent = airport.code;
              button.addEventListener("click", function () {
                selectAirport(airport);
              });
              suggestions.appendChild(button);
            });
          })
          .catch(function () {
            if (currentRequest !== requestId) return;
            suggestions.innerHTML =
              '<div class="airport-loading">Airport search is temporarily unavailable.</div>';
          });
      }, 250);
    });

    item.input.addEventListener("keydown", function (event) {
      const options = Array.from(suggestions.querySelectorAll(".airport-option"));
      if (event.key === "Escape") closeSuggestions();
      if (event.key === "ArrowDown" && options.length) {
        event.preventDefault();
        options[0].focus();
      }
    });

    suggestions.addEventListener("keydown", function (event) {
      const options = Array.from(suggestions.querySelectorAll(".airport-option"));
      const current = options.indexOf(document.activeElement);
      if (event.key === "Escape") {
        closeSuggestions();
        item.input.focus();
      } else if (event.key === "ArrowDown" && current < options.length - 1) {
        event.preventDefault();
        options[current + 1].focus();
      } else if (event.key === "ArrowUp") {
        event.preventDefault();
        if (current > 0) options[current - 1].focus();
        else item.input.focus();
      }
    });

    document.addEventListener("click", function (event) {
      if (!suggestions.contains(event.target) && event.target !== item.input) {
        closeSuggestions();
      }
    });
  });

  document
    .querySelectorAll("[data-extra-airport-suggestions]")
    .forEach(function (suggestions) {
      const inputId = suggestions.dataset.extraAirportSuggestions;
      const input = document.getElementById(inputId);
      const codeInput = input.nextElementSibling;
      let timer;

      input.setAttribute("autocomplete", "off");
      input.setAttribute("aria-autocomplete", "list");
      suggestions.id = inputId + "-suggestions";
      input.setAttribute("aria-controls", suggestions.id);

      function closeSuggestions() {
        suggestions.hidden = true;
      }

      input.addEventListener("input", function () {
        const query = input.value.trim();
        codeInput.value = "";
        window.clearTimeout(timer);
        if (query.length < 2) {
          closeSuggestions();
          return;
        }
        suggestions.hidden = false;
        suggestions.innerHTML =
          '<div class="airport-loading">Searching worldwide airports...</div>';
        timer = window.setTimeout(function () {
          fetch("/api/airports/?q=" + encodeURIComponent(query))
            .then(function (response) {
              return response.json();
            })
            .then(function (airports) {
              suggestions.innerHTML = "";
              if (!airports.length) {
                suggestions.innerHTML =
                  '<div class="airport-loading">No matching airport found.</div>';
                return;
              }
              airports.forEach(function (airport) {
                const button = document.createElement("button");
                button.type = "button";
                button.className = "airport-option";
                button.setAttribute("role", "option");
                button.innerHTML =
                  "<span><strong></strong><small></small></span><code></code>";
                button.querySelector("strong").textContent =
                  airport.city + ", " + airport.country;
                button.querySelector("small").textContent = airport.name;
                button.querySelector("code").textContent = airport.code;
                button.addEventListener("click", function () {
                  input.value = airport.city + " (" + airport.code + ")";
                  codeInput.value = airport.code;
                  closeSuggestions();
                });
                suggestions.appendChild(button);
              });
            });
        }, 250);
      });

      document.addEventListener("click", function (event) {
        if (!suggestions.contains(event.target) && event.target !== input) {
          closeSuggestions();
        }
      });
    });

  const swapButton = document.getElementById("swap-route");
  const originInput = document.querySelector("#id_origin_city");
  const destinationInput = document.querySelector("#id_destination_city");
  const originCountry = document.querySelector("#id_origin_country");
  const destinationCountry = document.querySelector("#id_destination_country");
  const originCode = document.querySelector("#id_origin_airport_code");
  const destinationCode = document.querySelector("#id_destination_airport_code");
  const originName = document.querySelector("#id_origin_airport_name");
  const destinationName = document.querySelector("#id_destination_airport_name");

  if (
    swapButton &&
    originInput &&
    destinationInput &&
    originCountry &&
    destinationCountry &&
    originCode &&
    destinationCode &&
    originName &&
    destinationName
  ) {
    swapButton.addEventListener("click", function () {
      [
        [originInput, destinationInput],
        [originCountry, destinationCountry],
        [originCode, destinationCode],
        [originName, destinationName],
      ].forEach(function (pair) {
        const original = pair[0].value;
        pair[0].value = pair[1].value;
        pair[1].value = original;
      });
    });
  }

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
