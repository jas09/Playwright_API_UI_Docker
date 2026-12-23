def test_reuse_authentication(browser):

    context = browser.new_context(storage_state="auth.json")

    try:
        page = context.new_page()
        page.goto("https://rahulshettyacademy.com/client/")

        # Verify authenticated dashboard
        assert "dashboard" in page.url.lower()

    finally:
        context.close()