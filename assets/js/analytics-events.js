(() => {
  "use strict";

  const config = window.__TCW_ANALYTICS__;
  if (!config || !config.enabled || typeof window.gtag !== "function") {
    return;
  }

  const storage = (() => {
    try {
      return window.sessionStorage;
    } catch (_error) {
      return null;
    }
  })();

  const read = (key) => {
    try {
      return storage ? storage.getItem(key) : null;
    } catch (_error) {
      return null;
    }
  };

  const write = (key, value) => {
    try {
      if (storage) {
        storage.setItem(key, value);
      }
    } catch (_error) {
      // Measurement must never interrupt form submission.
    }
  };

  const path = window.location.pathname;
  const pageLanguage = document.documentElement.lang || "unknown";
  const sourcePage =
    document.querySelector('input[name="source_page"]')?.value || path;

  const getUtm = (name) => {
    const value = new URLSearchParams(window.location.search).get(name);
    return value ? value.slice(0, 100) : "";
  };

  const referrerDomain = (() => {
    try {
      if (!document.referrer) return "";
      const referrer = new URL(document.referrer);
      return referrer.origin === window.location.origin ? "" : referrer.hostname;
    } catch (_error) {
      return "";
    }
  })();

  if (!read("tcw_attribution")) {
    write(
      "tcw_attribution",
      JSON.stringify({
        landing_page: path,
        page_language: pageLanguage,
        referrer_domain: referrerDomain,
        utm_source: getUtm("utm_source"),
        utm_medium: getUtm("utm_medium"),
        utm_campaign: getUtm("utm_campaign"),
      }),
    );
  }

  let attribution = {};
  try {
    attribution = JSON.parse(read("tcw_attribution") || "{}");
  } catch (_error) {
    attribution = {};
  }

  const send = (name, params = {}) => {
    window.gtag("event", name, {
      page_language: pageLanguage,
      source_page: sourcePage,
      landing_page: attribution.landing_page || path,
      referrer_domain: attribution.referrer_domain || "",
      utm_source: attribution.utm_source || "",
      utm_medium: attribution.utm_medium || "",
      utm_campaign: attribution.utm_campaign || "",
      ...params,
    });
  };

  const confirmationPath =
    /\/(?:de\/|es\/|fr\/|ja\/)?thank-you\/?$/.test(path);
  if (
    confirmationPath &&
    read("tcw_rfq_submit") &&
    !read("tcw_rfq_confirmation")
  ) {
    write("tcw_rfq_confirmation", "1");
    send("rfq_confirmation");
  }

  const forms = Array.from(document.querySelectorAll("form.rfq-form"));
  forms.forEach((form, index) => {
    let started = false;
    const formLocation = form.closest("[id='rfq']") ? "rfq_section" : "page";
    const formKey = `${path}:${index}`;

    form.addEventListener(
      "focusin",
      () => {
        if (started || read(`tcw_rfq_started:${formKey}`)) return;
        started = true;
        write(`tcw_rfq_started:${formKey}`, "1");
        send("rfq_start", { form_location: formLocation });
      },
      { once: true },
    );

    form.addEventListener("submit", () => {
      if (read(`tcw_rfq_submit:${formKey}`)) return;
      write(`tcw_rfq_submit:${formKey}`, "1");
      write("tcw_rfq_submit", "1");
      send("rfq_submit", { form_location: formLocation });
    });
  });
})();
