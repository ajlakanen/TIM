"""Server tests for textfield."""
from timApp.tests.server.timroutetest import TimRouteTest


class TextfieldInputTypeTest(TimRouteTest):
    def get_plugin_loader(self, markup: str):
        d = self.create_doc(
            initial_par=f"""
#- {{#t plugin=textfield}}
{markup}
        """
        )
        r = self.get(d.url, as_tree=True)
        return d, r.cssselect("tim-plugin-loader")[0]

    def test_date_is_accepted_and_saved_as_is(self):
        self.login_test1()
        d, loader = self.get_plugin_loader("inputType: date")
        self.assertFalse(loader.cssselect(".pluginError"))
        runner = loader.cssselect("textfield-runner")[0]
        self.assertEqual("date", self.get_plugin_json(runner)["markup"]["inputType"])
        self.post_answer("textfield", f"{d.id}.t", user_input={"c": "2027-01-15"})
        self.verify_answer_content(f"{d.id}.t", "c", "2027-01-15", self.test_user_1)

    def test_text_is_accepted(self):
        self.login_test1()
        _, loader = self.get_plugin_loader("inputType: text")
        self.assertFalse(loader.cssselect(".pluginError"))

    def test_unknown_input_type_is_markup_error(self):
        self.login_test1()
        _, loader = self.get_plugin_loader("inputType: time")
        errors = loader.cssselect(".pluginError li")
        self.assertEqual(1, len(errors))
        self.assertEqual(
            "inputType: Must be one of: text, date.",
            errors[0].text_content().strip(),
        )

    def test_date_with_textarea_is_markup_error(self):
        self.login_test1()
        _, loader = self.get_plugin_loader("inputType: date\ntextarea: true")
        errors = loader.cssselect(".pluginError li")
        self.assertEqual(1, len(errors))
        self.assertEqual(
            "inputType: date cannot be used together with textarea.",
            errors[0].text_content().strip(),
        )

    def test_static_html_uses_date_input(self):
        self.login_test1()
        _, loader = self.get_plugin_loader("inputType: date\nlazy: true")
        self.assertTrue(loader.cssselect('input[type="date"]'))
        self.assertFalse(loader.cssselect('input[type="text"]'))

    def test_static_html_uses_text_input_by_default(self):
        self.login_test1()
        _, loader = self.get_plugin_loader("lazy: true")
        self.assertTrue(loader.cssselect('input[type="text"]'))
