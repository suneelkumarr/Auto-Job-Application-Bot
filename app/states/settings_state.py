import reflex as rx


class SettingsState(rx.State):
    # Account
    display_name: str = "Alex Morgan"
    email: str = "alex@applyr.dev"
    timezone: str = "America/Los_Angeles"
    language: str = "en-US"
    avatar_seed: str = "applyr"

    # Notifications
    notify_new_matches: bool = True
    notify_drafts_ready: bool = True
    notify_recruiter_replies: bool = True
    notify_status_changes: bool = True
    notify_safety_blocks: bool = True
    notify_weekly_digest: bool = True
    notify_channel_email: bool = True
    notify_channel_push: bool = False
    notify_channel_desktop: bool = True
    digest_day: str = "monday"
    digest_time: str = "08:00"

    # Workspace
    theme: str = "light"  # light | system
    density: str = "comfortable"  # comfortable | compact
    sidebar_collapsed: bool = False
    default_landing: str = "/"
    show_match_score: bool = True
    show_salary: bool = True
    show_source_badges: bool = True
    keyboard_shortcuts: bool = True

    # Privacy / local data
    store_locally_only: bool = True  # locked on
    anonymous_analytics: bool = False
    crash_reporting: bool = True
    retain_activity_days: int = 90
    auto_delete_dismissed: bool = True

    # Danger zone confirmations
    confirm_reset_open: bool = False
    confirm_delete_open: bool = False

    # ---------- Events ----------

    @rx.event
    def set_display_name(self, v: str):
        self.display_name = v

    @rx.event
    def set_email(self, v: str):
        self.email = v

    @rx.event
    def set_timezone(self, v: str):
        self.timezone = v

    @rx.event
    def set_language(self, v: str):
        self.language = v

    @rx.event
    def set_avatar_seed(self, v: str):
        self.avatar_seed = v or "applyr"

    # Notifications
    @rx.event
    def toggle_notify_matches(self):
        self.notify_new_matches = not self.notify_new_matches

    @rx.event
    def toggle_notify_drafts(self):
        self.notify_drafts_ready = not self.notify_drafts_ready

    @rx.event
    def toggle_notify_replies(self):
        self.notify_recruiter_replies = not self.notify_recruiter_replies

    @rx.event
    def toggle_notify_status(self):
        self.notify_status_changes = not self.notify_status_changes

    @rx.event
    def toggle_notify_safety(self):
        self.notify_safety_blocks = not self.notify_safety_blocks

    @rx.event
    def toggle_notify_digest(self):
        self.notify_weekly_digest = not self.notify_weekly_digest

    @rx.event
    def toggle_channel_email(self):
        self.notify_channel_email = not self.notify_channel_email

    @rx.event
    def toggle_channel_push(self):
        self.notify_channel_push = not self.notify_channel_push

    @rx.event
    def toggle_channel_desktop(self):
        self.notify_channel_desktop = not self.notify_channel_desktop

    @rx.event
    def set_digest_day(self, v: str):
        self.digest_day = v

    @rx.event
    def set_digest_time(self, v: str):
        self.digest_time = v

    # Workspace
    @rx.event
    def set_theme(self, v: str):
        self.theme = v

    @rx.event
    def set_density(self, v: str):
        self.density = v

    @rx.event
    def toggle_sidebar_collapsed(self):
        self.sidebar_collapsed = not self.sidebar_collapsed

    @rx.event
    def set_default_landing(self, v: str):
        self.default_landing = v

    @rx.event
    def toggle_match_score(self):
        self.show_match_score = not self.show_match_score

    @rx.event
    def toggle_salary(self):
        self.show_salary = not self.show_salary

    @rx.event
    def toggle_source_badges(self):
        self.show_source_badges = not self.show_source_badges

    @rx.event
    def toggle_shortcuts(self):
        self.keyboard_shortcuts = not self.keyboard_shortcuts

    # Privacy
    @rx.event
    def toggle_local_only(self):
        return rx.toast(
            "Local-only storage is a foundational privacy guarantee and cannot be disabled.",
            duration=3500,
        )

    @rx.event
    def toggle_analytics(self):
        self.anonymous_analytics = not self.anonymous_analytics

    @rx.event
    def toggle_crash_reports(self):
        self.crash_reporting = not self.crash_reporting

    @rx.event
    def set_retain_days(self, v: str):
        try:
            self.retain_activity_days = max(7, min(365, int(float(v))))
        except ValueError:
            self.retain_activity_days = 90

    @rx.event
    def toggle_auto_delete_dismissed(self):
        self.auto_delete_dismissed = not self.auto_delete_dismissed

    # Danger zone
    @rx.event
    def open_reset_confirm(self):
        self.confirm_reset_open = True

    @rx.event
    def close_reset_confirm(self):
        self.confirm_reset_open = False

    @rx.event
    def open_delete_confirm(self):
        self.confirm_delete_open = True

    @rx.event
    def close_delete_confirm(self):
        self.confirm_delete_open = False

    @rx.event
    def confirm_reset(self):
        self.confirm_reset_open = False
        return rx.toast(
            "Workspace reset to defaults. Your profile and applications are unchanged.",
            duration=3000,
        )

    @rx.event
    def confirm_delete(self):
        self.confirm_delete_open = False
        return rx.toast(
            "All local Applyr data deleted from this device.",
            duration=3000,
        )

    @rx.event
    def export_data(self):
        return rx.toast(
            "Exported your Applyr data as JSON to your Downloads folder.",
            duration=3000,
        )

    @rx.event
    def sign_out(self):
        return rx.toast(
            "Signed out. See you soon.",
            duration=2500,
        )

    @rx.event
    def save_settings(self):
        return rx.toast(
            "Settings saved locally.",
            duration=2500,
        )
