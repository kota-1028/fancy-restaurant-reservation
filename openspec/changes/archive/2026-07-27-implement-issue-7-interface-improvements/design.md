## Context

The reservation form is the only template today; the home, reservation list, and completion views return inline text. The form has basic labels and alert roles, but there is no shared page structure, site navigation, stylesheet, responsive behavior, or consistent presentation. Issue 7 improves the existing pages only and must preserve their URLs, HTTP methods, validation, and reservation creation behavior.

## Goals / Non-Goals

**Goals:**

- Establish a reusable Django base template with semantic header, navigation, main-content, and footer regions.
- Render every existing public reservation page through a page-specific template that extends the base template.
- Serve one application stylesheet for an uncluttered responsive layout, readable form controls, and visible keyboard focus.
- Make the reservation form's labels, required inputs, and validation feedback programmatically associated and understandable.

**Non-Goals:**

- Change models, migrations, URLs, HTTP response behavior, form fields, or reservation business logic.
- Add JavaScript, HTMX, third-party CSS frameworks, animations, themes, or complex visual effects.
- Implement authentication pages, reservation history, or unavailable-timeslot suggestions.

## Decisions

- Place `base.html` and page templates in the reservations application's template directory. App template discovery is already enabled, keeping this presentation layer co-located with the views it serves. A project-level template directory was considered, but would add configuration for one small app.
- Replace inline `HttpResponse` page content with `render()` calls while retaining each view's URL and response status. This creates reusable presentation without changing the accepted endpoint contract.
- Use a single app-level static CSS file loaded by `base.html` with Django's `{% static %}` tag. `django.contrib.staticfiles` is already installed, so no dependency or runtime configuration change is required. Inline styles were rejected because the issue requires presentation outside HTML.
- Render form controls explicitly rather than through `{{ form.as_p }}`. This allows labels, help text, required markers, `aria-describedby`, and field-level errors to remain consistently associated while the existing form validation remains unchanged.
- Use CSS media queries and flexible sizing for small screens instead of JavaScript or separate mobile markup. This keeps one semantic document structure across screen sizes and respects the issue's no-JavaScript constraint.

## Risks / Trade-offs

- Template conversion can unintentionally remove text expected by existing view tests -> Preserve each page's identifying heading and update tests to assert template-visible content rather than inline response implementation.
- CSS is not exercised by browser-based tests -> Assert the stylesheet link and semantic/error markup in Django tests; manually verify narrow and keyboard navigation in a development browser.
- Explicit form rendering can drift when fields change -> Keep the form's three known fields in the template and add tests for their labels and validation feedback.
