import reflex as rx
from app.components.layout import shell
from app.states.sources_state import SourcesState, JobSource, WatchlistTerm


def _cadence_options() -> list[rx.Component]:
    return [
        rx.el.option("Every 5 minutes", value="5m"),
        rx.el.option("Every 15 minutes", value="15m"),
        rx.el.option("Every 30 minutes", value="30m"),
        rx.el.option("Every hour", value="1h"),
        rx.el.option("Every 3 hours", value="3h"),
        rx.el.option("Every 6 hours", value="6h"),
        rx.el.option("Once daily", value="daily"),
    ]


def _kind_pill(kind: rx.Var) -> rx.Component:
    return rx.match(
        kind,
        (
            "aggregator",
            rx.el.span(
                "Aggregator",
                class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-blue-50 text-blue-700 border border-blue-100",
            ),
        ),
        (
            "ats",
            rx.el.span(
                "ATS",
                class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-violet-50 text-violet-700 border border-violet-100",
            ),
        ),
        (
            "company",
            rx.el.span(
                "Company site",
                class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-emerald-50 text-emerald-700 border border-emerald-100",
            ),
        ),
        (
            "custom",
            rx.el.span(
                "Custom feed",
                class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-gray-100 text-gray-700 border border-gray-200",
            ),
        ),
        rx.el.span(
            kind,
            class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-gray-100 text-gray-700",
        ),
    )


def _connection_status(source: JobSource) -> rx.Component:
    return rx.cond(
        source["connected"],
        rx.cond(
            source["paused"],
            rx.el.span(
                rx.el.span(class_name="h-1.5 w-1.5 rounded-full bg-amber-500"),
                "Paused",
                class_name="inline-flex items-center gap-1.5 text-[11px] font-medium text-amber-700",
            ),
            rx.el.span(
                rx.el.span(
                    class_name="h-1.5 w-1.5 rounded-full bg-emerald-500"
                ),
                "Connected",
                class_name="inline-flex items-center gap-1.5 text-[11px] font-medium text-emerald-700",
            ),
        ),
        rx.el.span(
            rx.el.span(class_name="h-1.5 w-1.5 rounded-full bg-gray-400"),
            "Not connected",
            class_name="inline-flex items-center gap-1.5 text-[11px] font-medium text-gray-500",
        ),
    )


def _safety_banner() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon("shield-check", class_name="h-4 w-4 text-white"),
                class_name="h-9 w-9 rounded-md bg-blue-600 flex items-center justify-center shrink-0",
            ),
            rx.el.div(
                rx.el.p(
                    "Sources only discover — never submit",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    "Applyr reads public job postings from these sources to surface matches. It never applies, messages recruiters, "
                    "or interacts with your accounts on any platform.",
                    class_name="text-xs text-gray-500 mt-0.5 leading-relaxed",
                ),
                class_name="flex-1 min-w-0",
            ),
            class_name="flex items-center gap-3 flex-1 min-w-0",
        ),
        rx.el.div(
            rx.cond(
                SourcesState.global_pause,
                rx.el.button(
                    rx.icon("play", class_name="h-3.5 w-3.5"),
                    "Resume all",
                    on_click=SourcesState.toggle_global_pause,
                    class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-gray-900 text-white text-sm font-medium hover:bg-gray-800",
                    type="button",
                ),
                rx.el.button(
                    rx.icon("pause", class_name="h-3.5 w-3.5"),
                    "Pause all discovery",
                    on_click=SourcesState.toggle_global_pause,
                    class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-gray-700 text-sm font-medium hover:bg-gray-50",
                    type="button",
                ),
            ),
            class_name="shrink-0",
        ),
        class_name="flex items-center justify-between gap-4 bg-white border border-gray-200 rounded-lg p-4",
    )


def _stat(
    icon: str, label: str, value: rx.Var | int, tone: str = "blue"
) -> rx.Component:
    tone_cls = {
        "blue": "bg-blue-50 text-blue-600",
        "emerald": "bg-emerald-50 text-emerald-600",
        "amber": "bg-amber-50 text-amber-600",
        "gray": "bg-gray-100 text-gray-600",
    }[tone]
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name="h-4 w-4"),
            class_name=f"h-8 w-8 rounded-md flex items-center justify-center shrink-0 {tone_cls}",
        ),
        rx.el.div(
            rx.el.p(label, class_name="text-[11px] font-medium text-gray-500"),
            rx.el.p(
                value,
                class_name="text-lg font-semibold text-gray-900 tabular-nums leading-none mt-0.5",
            ),
        ),
        class_name="flex items-center gap-2.5 bg-white border border-gray-200 rounded-lg p-3",
    )


def _stat_row() -> rx.Component:
    return rx.el.div(
        _stat(
            "plug", "Connected sources", SourcesState.connected_count, "blue"
        ),
        _stat(
            "compass",
            "Jobs discovered today",
            SourcesState.jobs_today_total,
            "emerald",
        ),
        _stat("pause", "Paused sources", SourcesState.paused_count, "amber"),
        _stat(
            "layers", "Total sources", SourcesState.total_source_count, "gray"
        ),
        class_name="grid grid-cols-2 lg:grid-cols-4 gap-3",
    )


def _kind_btn(label: str, value: str) -> rx.Component:
    active = SourcesState.kind_filter == value
    return rx.el.button(
        label,
        on_click=lambda: SourcesState.set_kind(value),
        class_name=rx.cond(
            active,
            "h-7 px-2.5 rounded-md bg-gray-900 text-white text-xs font-medium",
            "h-7 px-2.5 rounded-md text-xs font-medium text-gray-600 hover:bg-gray-100",
        ),
        type="button",
    )


def _filters() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon("search", class_name="h-3.5 w-3.5 text-gray-400 shrink-0"),
            rx.el.input(
                placeholder="Search sources…",
                default_value=SourcesState.search_query,
                on_change=SourcesState.set_search.debounce(400),
                class_name="bg-transparent border-0 outline-hidden text-sm placeholder:text-gray-400 flex-1 min-w-0",
            ),
            class_name="flex items-center gap-2 h-9 px-3 rounded-md border border-gray-200 bg-white flex-1 min-w-[240px]",
        ),
        rx.el.div(
            _kind_btn("All", "all"),
            _kind_btn("Aggregators", "aggregator"),
            _kind_btn("ATS", "ats"),
            _kind_btn("Company sites", "company"),
            _kind_btn("Custom", "custom"),
            class_name="flex items-center gap-1 p-1 rounded-md bg-gray-100 w-fit",
        ),
        class_name="flex items-center gap-3 flex-wrap",
    )


def _source_card(source: JobSource) -> rx.Component:
    is_selected = SourcesState.selected_id == source["id"]
    return rx.el.button(
        rx.el.div(
            rx.el.div(
                rx.icon(source["icon"], class_name="h-4 w-4 text-gray-700"),
                class_name="h-9 w-9 rounded-md bg-gray-50 border border-gray-200 flex items-center justify-center shrink-0",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        source["name"],
                        class_name="text-sm font-semibold text-gray-900 text-left leading-tight",
                    ),
                    _kind_pill(source["kind"]),
                    class_name="flex items-center gap-2 flex-wrap",
                ),
                rx.el.p(
                    source["description"],
                    class_name="text-xs text-gray-500 text-left mt-0.5 leading-relaxed line-clamp-2",
                ),
                class_name="flex-1 min-w-0",
            ),
            class_name="flex items-start gap-3",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Today",
                    class_name="text-[10px] font-medium text-gray-500 uppercase tracking-wider",
                ),
                rx.el.p(
                    source["jobs_today"],
                    class_name="text-base font-semibold text-gray-900 tabular-nums leading-none mt-0.5",
                ),
                class_name="text-left",
            ),
            rx.el.div(
                rx.el.p(
                    "All-time",
                    class_name="text-[10px] font-medium text-gray-500 uppercase tracking-wider",
                ),
                rx.el.p(
                    source["total_jobs"],
                    class_name="text-base font-semibold text-gray-900 tabular-nums leading-none mt-0.5",
                ),
                class_name="text-left",
            ),
            rx.el.div(
                rx.el.p(
                    "Cadence",
                    class_name="text-[10px] font-medium text-gray-500 uppercase tracking-wider",
                ),
                rx.el.p(
                    source["sync_cadence"],
                    class_name="text-sm font-semibold text-gray-800 leading-none mt-1",
                ),
                class_name="text-left",
            ),
            class_name="grid grid-cols-3 gap-3 mt-3",
        ),
        rx.el.div(
            _connection_status(source),
            rx.el.div(
                rx.icon("refresh-cw", class_name="h-3 w-3 text-gray-400"),
                rx.el.span(
                    source["last_sync"], class_name="text-[11px] text-gray-500"
                ),
                class_name="flex items-center gap-1",
            ),
            class_name="flex items-center justify-between mt-3 pt-3 border-t border-gray-100",
        ),
        on_click=lambda: SourcesState.select_source(source["id"]),
        class_name=rx.cond(
            is_selected,
            "text-left p-3.5 rounded-lg border border-blue-300 bg-blue-50/40 ring-1 ring-blue-100 transition-all",
            "text-left p-3.5 rounded-lg border border-gray-200 bg-white hover:border-gray-300 hover:bg-gray-50/60 transition-all",
        ),
        type="button",
    )


def _sources_grid() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Sources",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    rx.el.span(SourcesState.filtered_sources.length()),
                    rx.el.span(" of ", class_name="text-gray-400"),
                    rx.el.span(SourcesState.total_source_count),
                    rx.el.span(" shown", class_name="text-gray-400"),
                    class_name="text-xs text-gray-600 mt-0.5",
                ),
            ),
            rx.el.button(
                rx.icon("plus", class_name="h-3.5 w-3.5"),
                "Add source",
                class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-700 hover:bg-gray-50",
                type="button",
            ),
            class_name="flex items-center justify-between gap-3 px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.foreach(SourcesState.filtered_sources, _source_card),
            class_name="grid grid-cols-1 md:grid-cols-2 gap-3 p-3",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _toggle_switch(checked: rx.Var, on_click) -> rx.Component:
    return rx.el.button(
        rx.el.span(
            class_name=rx.cond(
                checked,
                "h-3.5 w-3.5 rounded-full bg-white shadow-xs translate-x-4 transition-transform",
                "h-3.5 w-3.5 rounded-full bg-white shadow-xs translate-x-0.5 transition-transform",
            ),
        ),
        on_click=on_click,
        class_name=rx.cond(
            checked,
            "h-5 w-9 rounded-full bg-blue-600 flex items-center transition-colors shrink-0",
            "h-5 w-9 rounded-full bg-gray-200 flex items-center transition-colors shrink-0",
        ),
        type="button",
    )


def _detail_row(
    icon: str, title: str, detail: str, control: rx.Component
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name="h-4 w-4 text-gray-500 mt-0.5"),
            rx.el.div(
                rx.el.p(title, class_name="text-sm font-medium text-gray-900"),
                rx.el.p(
                    detail,
                    class_name="text-xs text-gray-500 mt-0.5 leading-relaxed",
                ),
                class_name="flex-1 min-w-0",
            ),
            class_name="flex items-start gap-2.5 flex-1",
        ),
        control,
        class_name="flex items-start justify-between gap-3 py-3",
    )


def _detail_panel() -> rx.Component:
    src = SourcesState.selected_source
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.icon(src["icon"], class_name="h-4 w-4 text-gray-700"),
                class_name="h-10 w-10 rounded-md bg-gray-50 border border-gray-200 flex items-center justify-center shrink-0",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        src["name"],
                        class_name="text-base font-semibold text-gray-900 leading-tight",
                    ),
                    _kind_pill(src["kind"]),
                    class_name="flex items-center gap-2 flex-wrap",
                ),
                rx.el.p(
                    src["description"],
                    class_name="text-xs text-gray-500 mt-1 leading-relaxed",
                ),
                class_name="flex-1 min-w-0",
            ),
            class_name="flex items-start gap-3 px-4 py-4 border-b border-gray-200",
        ),
        rx.el.div(
            _detail_row(
                "plug",
                "Connection",
                rx.cond(
                    src["connected"],
                    "Connected. Read-only ingestion of public listings.",
                    "Not connected. Enable to begin polling for public listings.",
                ),
                _toggle_switch(
                    src["connected"],
                    lambda: SourcesState.toggle_connected(src["id"]),
                ),
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _detail_row(
                "pause",
                "Pause this source",
                "Keeps the connection but skips syncs until you resume.",
                _toggle_switch(
                    src["paused"],
                    lambda: SourcesState.toggle_paused(src["id"]),
                ),
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            rx.el.div(
                rx.el.div(
                    rx.icon("timer", class_name="h-4 w-4 text-gray-500 mt-0.5"),
                    rx.el.div(
                        rx.el.p(
                            "Sync cadence",
                            class_name="text-sm font-medium text-gray-900",
                        ),
                        rx.el.p(
                            "How often the assistant checks this source for new roles.",
                            class_name="text-xs text-gray-500 mt-0.5",
                        ),
                        rx.el.div(
                            rx.el.select(
                                *_cadence_options(),
                                value=src["sync_cadence"],
                                on_change=SourcesState.set_selected_cadence,
                                class_name="h-8 pl-2.5 pr-8 rounded-md border border-gray-200 bg-white text-xs text-gray-700 appearance-none cursor-pointer focus:border-blue-500 outline-hidden",
                            ),
                            rx.icon(
                                "chevron-down",
                                class_name="h-3 w-3 text-gray-400 absolute right-2 top-1/2 -translate-y-1/2 pointer-events-none",
                            ),
                            class_name="relative inline-block mt-2",
                        ),
                        class_name="flex-1",
                    ),
                    class_name="flex items-start gap-2.5",
                ),
                class_name="py-3",
            ),
            class_name="px-4 divide-y divide-gray-100",
        ),
        rx.el.div(
            rx.el.p(
                "Discovery filters",
                class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500",
            ),
            rx.el.p(
                "Source-specific — combines with your global watchlist and profile preferences.",
                class_name="text-[11px] text-gray-500 mt-0.5",
            ),
            rx.el.div(
                _detail_row(
                    "globe",
                    "Include remote listings",
                    "Fully-remote roles listed via this source.",
                    _toggle_switch(
                        src["include_remote"],
                        SourcesState.toggle_selected_remote,
                    ),
                ),
                rx.el.div(class_name="border-t border-gray-100"),
                _detail_row(
                    "building-2",
                    "Include hybrid listings",
                    "Hybrid roles based in your preferred cities.",
                    _toggle_switch(
                        src["include_hybrid"],
                        SourcesState.toggle_selected_hybrid,
                    ),
                ),
                rx.el.div(class_name="border-t border-gray-100"),
                _detail_row(
                    "map-pin",
                    "Include on-site listings",
                    "On-site roles inside your preferred cities.",
                    _toggle_switch(
                        src["include_onsite"],
                        SourcesState.toggle_selected_onsite,
                    ),
                ),
                class_name="mt-2 divide-y divide-gray-100",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.label(
                        "Minimum match score",
                        class_name="text-sm font-medium text-gray-900",
                    ),
                    rx.el.span(
                        f"{src['min_match']}%",
                        class_name="text-sm font-semibold text-gray-900 tabular-nums",
                    ),
                    class_name="flex items-center justify-between",
                ),
                rx.el.input(
                    type="range",
                    min="0",
                    max="100",
                    step="5",
                    default_value=src["min_match"].to_string(),
                    on_change=SourcesState.set_selected_min_match.throttle(200),
                    class_name="w-full h-1.5 mt-2 accent-blue-600 cursor-pointer",
                ),
                rx.el.p(
                    "Listings below this score won't appear in your Discover feed.",
                    class_name="text-[11px] text-gray-500 mt-1",
                ),
                class_name="py-3 border-t border-gray-100",
            ),
            class_name="px-4 py-3 border-t border-gray-100",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "shield-check",
                    class_name="h-3.5 w-3.5 text-blue-600 shrink-0 mt-0.5",
                ),
                rx.el.p(
                    src["notes"],
                    class_name="text-[11px] text-gray-600 leading-relaxed",
                ),
                class_name="flex items-start gap-2 p-2.5 rounded-md bg-blue-50/60 border border-blue-100",
            ),
            class_name="px-4 py-3",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("refresh-cw", class_name="h-3.5 w-3.5"),
                "Sync now",
                on_click=lambda: SourcesState.sync_now(src["id"]),
                disabled=~src["connected"],
                class_name=rx.cond(
                    src["connected"],
                    "inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-700 hover:bg-gray-50",
                    "inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-gray-100 text-gray-400 text-sm font-medium cursor-not-allowed",
                ),
                type="button",
            ),
            rx.el.div(class_name="flex-1"),
            rx.cond(
                src["connected"],
                rx.el.button(
                    rx.icon("unplug", class_name="h-3.5 w-3.5"),
                    "Disconnect",
                    on_click=lambda: SourcesState.toggle_connected(src["id"]),
                    class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md text-sm font-medium text-rose-700 hover:bg-rose-50",
                    type="button",
                ),
                rx.el.button(
                    rx.icon("plug", class_name="h-3.5 w-3.5"),
                    "Connect",
                    on_click=lambda: SourcesState.toggle_connected(src["id"]),
                    class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-blue-600 text-white text-sm font-medium hover:bg-blue-700",
                    type="button",
                ),
            ),
            class_name="flex items-center gap-2 px-4 py-3 border-t border-gray-200 bg-gray-50/50 rounded-b-lg",
        ),
        class_name="bg-white border border-gray-200 rounded-lg flex flex-col sticky top-24",
    )


def _term_chip(term: WatchlistTerm, tone: str) -> rx.Component:
    tone_cls = {
        "blue": "bg-blue-50 text-blue-700 border-blue-100",
        "rose": "bg-rose-50 text-rose-700 border-rose-100",
        "violet": "bg-violet-50 text-violet-700 border-violet-100",
        "emerald": "bg-emerald-50 text-emerald-700 border-emerald-100",
    }[tone]
    return rx.el.span(
        rx.el.span(term["term"]),
        rx.el.button(
            rx.icon("x", class_name="h-3 w-3"),
            on_click=lambda: SourcesState.remove_term(term["id"]),
            class_name="opacity-70 hover:opacity-100",
            type="button",
        ),
        class_name=f"inline-flex items-center gap-1 text-[11px] font-medium px-2 py-0.5 rounded-full border {tone_cls}",
    )


def _watchlist_group(
    title: str, description: str, icon: str, terms: rx.Var, tone: str
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(icon, class_name="h-3.5 w-3.5 text-gray-500"),
                rx.el.p(
                    title, class_name="text-sm font-semibold text-gray-900"
                ),
                rx.el.span(
                    terms.length(),
                    class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-gray-100 text-gray-600",
                ),
                class_name="flex items-center gap-1.5",
            ),
            rx.el.p(description, class_name="text-xs text-gray-500 mt-0.5"),
            class_name="mb-2",
        ),
        rx.cond(
            terms.length() > 0,
            rx.el.div(
                rx.foreach(terms, lambda t: _term_chip(t, tone)),
                class_name="flex flex-wrap gap-1.5",
            ),
            rx.el.p(
                "Nothing here yet.",
                class_name="text-xs text-gray-400 italic",
            ),
        ),
        class_name="py-3 border-b border-gray-100 last:border-b-0",
    )


def _watchlist_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Discovery watchlist",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    "Terms applied across every connected source before results reach your Discover feed.",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            _watchlist_group(
                "Keywords",
                "Roles matching any of these terms are prioritized.",
                "sparkles",
                SourcesState.keyword_terms,
                "blue",
            ),
            _watchlist_group(
                "Exclude",
                "Roles matching any of these are dropped before you see them.",
                "shield-x",
                SourcesState.exclude_terms,
                "rose",
            ),
            _watchlist_group(
                "Companies to watch",
                "Direct company careers pages ingested continuously.",
                "building-2",
                SourcesState.company_terms,
                "violet",
            ),
            _watchlist_group(
                "Preferred locations",
                "Only roles matching one of these locations reach Discover.",
                "map-pin",
                SourcesState.location_terms,
                "emerald",
            ),
            class_name="px-4 divide-y divide-gray-100",
        ),
        rx.el.form(
            rx.el.div(
                rx.el.input(
                    name="term",
                    placeholder="Add a term…",
                    class_name="flex-1 h-9 px-3 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden text-gray-900 bg-white",
                ),
                rx.el.div(
                    rx.el.select(
                        rx.el.option("Keyword", value="keyword"),
                        rx.el.option("Exclude", value="exclude"),
                        rx.el.option("Company", value="company"),
                        rx.el.option("Location", value="location"),
                        name="kind",
                        default_value=SourcesState.new_term_kind,
                        class_name="h-9 pl-3 pr-8 rounded-md border border-gray-200 bg-white text-sm text-gray-700 appearance-none cursor-pointer focus:border-blue-500 outline-hidden",
                    ),
                    rx.icon(
                        "chevron-down",
                        class_name="h-3.5 w-3.5 text-gray-400 absolute right-2.5 top-1/2 -translate-y-1/2 pointer-events-none",
                    ),
                    class_name="relative",
                ),
                rx.el.button(
                    rx.icon("plus", class_name="h-3.5 w-3.5"),
                    "Add",
                    class_name="inline-flex items-center gap-1.5 h-9 px-3 rounded-md bg-gray-900 text-white text-sm font-medium hover:bg-gray-800",
                    type="submit",
                ),
                class_name="flex items-center gap-2 flex-wrap",
            ),
            on_submit=SourcesState.add_term,
            reset_on_submit=True,
            class_name="px-4 py-3 border-t border-gray-100 bg-gray-50/50 rounded-b-lg",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _global_safety_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.icon("shield-check", class_name="h-4 w-4 text-blue-600"),
                class_name="h-7 w-7 rounded-md bg-blue-50 flex items-center justify-center",
            ),
            rx.el.div(
                rx.el.p(
                    "Discovery safety",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    "Applyr will never submit applications automatically — these rules govern discovery only.",
                    class_name="text-xs text-gray-500 mt-0.5 leading-relaxed",
                ),
            ),
            class_name="flex items-center gap-2.5 px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            _detail_row(
                "moon",
                "Quiet hours",
                f"Skip syncs during {SourcesState.quiet_hours_range} to keep pacing polite.",
                _toggle_switch(
                    SourcesState.quiet_hours_enabled,
                    SourcesState.toggle_quiet_hours,
                ),
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon("clock", class_name="h-4 w-4 text-gray-500 mt-0.5"),
                    rx.el.div(
                        rx.el.p(
                            "Quiet hours range",
                            class_name="text-sm font-medium text-gray-900",
                        ),
                        rx.el.p(
                            "Freeform — assistant respects your device's local time.",
                            class_name="text-xs text-gray-500 mt-0.5",
                        ),
                        rx.el.input(
                            default_value=SourcesState.quiet_hours_range,
                            on_change=SourcesState.set_quiet_range.debounce(
                                400
                            ),
                            class_name="w-full h-8 px-2.5 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden text-gray-900 bg-white mt-2",
                        ),
                        class_name="flex-1",
                    ),
                    class_name="flex items-start gap-2.5",
                ),
                class_name="py-3 border-t border-gray-100",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon("gauge", class_name="h-4 w-4 text-gray-500 mt-0.5"),
                    rx.el.div(
                        rx.el.p(
                            "Max discoveries per day",
                            class_name="text-sm font-medium text-gray-900",
                        ),
                        rx.el.p(
                            "Caps how many new roles the assistant will surface daily. Prevents inbox overwhelm.",
                            class_name="text-xs text-gray-500 mt-0.5 leading-relaxed",
                        ),
                        rx.el.div(
                            rx.el.input(
                                type="number",
                                default_value=SourcesState.max_daily_discoveries.to_string(),
                                on_change=SourcesState.set_max_discoveries.debounce(
                                    400
                                ),
                                min="1",
                                max="500",
                                class_name="w-20 h-8 px-2 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden text-gray-900 bg-white",
                            ),
                            rx.el.span(
                                "new roles/day",
                                class_name="text-xs text-gray-500",
                            ),
                            class_name="flex items-center gap-2 mt-2",
                        ),
                        class_name="flex-1",
                    ),
                    class_name="flex items-start gap-2.5",
                ),
                class_name="py-3 border-t border-gray-100",
            ),
            class_name="px-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "info",
                    class_name="h-3.5 w-3.5 text-blue-600 shrink-0 mt-0.5",
                ),
                rx.el.p(
                    "Sources are read-only. Applyr never posts, applies, or authenticates into your accounts on any platform — it only reads public postings and prepares tailored drafts for your review.",
                    class_name="text-[11px] text-gray-600 leading-relaxed",
                ),
                class_name="flex items-start gap-2 p-3 rounded-md bg-blue-50/60 border border-blue-100",
            ),
            class_name="px-4 pb-4 pt-1",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def sources_page() -> rx.Component:
    return shell(
        "Job sources",
        "Where the assistant watches for new roles — configured, paused, or disconnected on your terms.",
        "sources",
        _safety_banner(),
        _stat_row(),
        _filters(),
        rx.el.div(
            rx.el.div(
                _sources_grid(),
                _watchlist_card(),
                _global_safety_card(),
                class_name="flex flex-col gap-4 min-w-0",
            ),
            rx.el.div(
                _detail_panel(),
                class_name="min-w-0",
            ),
            class_name="grid grid-cols-1 xl:grid-cols-[minmax(0,1fr)_400px] gap-4 items-start",
        ),
    )
