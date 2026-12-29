import re

import sublime
import sublime_plugin


PLACEHOLDER = re.compile(r"\{\{(\d+)\}\}")


def placeholders(text):
    return sorted({int(match) for match in PLACEHOLDER.findall(text)})


class WhatsappTemplateCheckCommand(sublime_plugin.TextCommand):
    def run(self, edit):
        text = self.view.substr(sublime.Region(0, self.view.size()))
        found = placeholders(text)
        if not found:
            sublime.status_message("WhatsApp template: no placeholders found")
            return
        expected = list(range(1, max(found) + 1))
        missing = [number for number in expected if number not in found]
        if missing:
            sublime.status_message(
                "WhatsApp template: missing placeholder(s) "
                + ", ".join(str(number) for number in missing)
            )
        else:
            sublime.status_message(
                "WhatsApp template: %d placeholder(s), sequence looks complete" % len(found)
            )


class WhatsappTemplateInsertPlaceholderCommand(sublime_plugin.TextCommand):
    def run(self, edit):
        text = self.view.substr(sublime.Region(0, self.view.size()))
        found = placeholders(text)
        next_number = (max(found) + 1) if found else 1
        for region in self.view.sel():
            self.view.replace(edit, region, "{{%d}}" % next_number)
