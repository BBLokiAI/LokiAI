from __future__ import annotations

from dataclasses import dataclass
from textwrap import dedent
import random
import re
from typing import List, Sequence


@dataclass
class ChatMessage:
    role: str
    content: str


class WorldbuildingAssistant:
    """Rule-based chatbot for worldbuilding and writing help.

    The assistant is deterministic when a ``random_seed`` is provided and keeps
    a small conversational history to mirror user-supplied names or motifs.
    """

    def __init__(self, random_seed: int | None = None, history_limit: int = 6):
        self.random = random.Random(random_seed)
        self.history_limit = history_limit
        self.history: List[ChatMessage] = []

    def register_message(self, role: str, content: str) -> None:
        self.history.append(ChatMessage(role=role, content=content))
        if len(self.history) > self.history_limit:
            self.history.pop(0)

    def respond(self, prompt: str) -> str:
        prompt = prompt.strip()
        self.register_message("user", prompt)
        mode = "writer" if self._is_writer_request(prompt) else "worldbuilding"

        if mode == "writer":
            response = self._build_writer_response(prompt)
        else:
            response = self._build_worldbuilding_response(prompt)

        self.register_message("assistant", response)
        return response

    # --- mode detection helpers -------------------------------------------------
    def _is_writer_request(self, prompt: str) -> bool:
        writer_keywords = {
            "rewrite",
            "revise",
            "tone",
            "narrate",
            "sentence",
            "paragraph",
            "dialogue",
            "copyedit",
            "tighten",
            "wording",
            "pacing",
        }
        lowered = prompt.lower()
        return any(word in lowered for word in writer_keywords)

    # --- response builders ------------------------------------------------------
    def _build_worldbuilding_response(self, prompt: str) -> str:
        topics = self._collect_topics(prompt)
        anchor = topics[0] if topics else self.random.choice(self._default_topics())

        tone = self._weighted_choice(
            [
                (3, "optimistic"),
                (3, "mythic"),
                (2, "haunting"),
                (2, "grounded"),
                (1, "unsettling"),
            ]
        )
        location_hook = self._build_location_hook(anchor)
        culture_detail = self._build_culture_detail(anchor)
        conflict = self._build_conflict(anchor)
        sensory = self._build_sensory_detail(anchor)
        plot = self._build_plot_progression(anchor)
        callback = self._callback_line(topics)

        return dedent(
            f"""
            🌌 Premise: A {tone} thread around {anchor}.
            Location Hook: {location_hook}
            Culture Detail: {culture_detail}
            Conflict: {conflict}
            Sensory Detail: {sensory}
            Forward Beat: {plot}
            Callback: {callback}
            """
        ).strip()

    def _build_writer_response(self, prompt: str) -> str:
        topics = self._collect_topics(prompt)
        anchor = topics[0] if topics else "your scene"
        tone = self._weighted_choice(
            [
                (3, "warm and steady"),
                (3, "mysterious"),
                (2, "dramatic"),
                (2, "hopeful"),
                (1, "somber"),
            ]
        )
        rewrite = self._rewrite_snippet(prompt, tone)
        edits = self._edit_suggestions(anchor)
        next_line = self._next_line_suggestion(anchor, tone)

        return dedent(
            f"""
            ✍️ Rewrite: {rewrite}
            Edits to consider:
            - {edits[0]}
            - {edits[1]}
            Forward beat: {next_line}
            """
        ).strip()

    # --- writer helpers ---------------------------------------------------------
    def _rewrite_snippet(self, prompt: str, tone: str) -> str:
        clean = re.sub(r"\s+", " ", prompt).strip().rstrip(" .!")
        if len(clean) > 140:
            clean = clean[:137] + "..."
        if not clean:
            clean = "the moment you want to rewrite"
        return f"{clean}, retold with a {tone} cadence and clearer stakes."

    def _edit_suggestions(self, anchor: str) -> List[str]:
        suggestions = [
            f"Anchor the viewpoint on {anchor} and keep verbs active.",
            "Layer a sensory cue (sound, scent, or texture) into the first line.",
            "Close the paragraph with an image that hints at consequence.",
            "Trim filler qualifiers; swap them for specific nouns.",
        ]
        self.random.shuffle(suggestions)
        return suggestions[:2]

    def _next_line_suggestion(self, anchor: str, tone: str) -> str:
        return (
            f"A {tone} beat: {anchor} notices a small detail that shifts their resolve, "
            f"hinting at what must change next."
        )

    # --- worldbuilding helpers --------------------------------------------------
    def _build_location_hook(self, anchor: str) -> str:
        locations = [
            f"A tiered city around {anchor}, stitched together by rope bridges and windshrines.",
            f"Carved tunnels beneath {anchor}, lit by bio-luminescent moss and whispered legends.",
            f"A market floating above {anchor}, where merchants trade in memories and weather rights.",
            f"An observatory on {anchor}, tracking storms that decide which clan rules next.",
        ]
        return self.random.choice(locations)

    def _build_culture_detail(self, anchor: str) -> str:
        details = [
            f"Festivals of story-weaving where every guest must add a truth about {anchor}.",
            f"Guilds mark status with ink that fades if members break their oath to {anchor}.",
            f"Elders pass down map-songs; the melody changes whenever {anchor} changes hands.",
            f"Oral histories woven into fabrics, worn only when negotiations about {anchor} occur.",
        ]
        return self.random.choice(details)

    def _build_conflict(self, anchor: str) -> str:
        conflicts = [
            f"A faction wants to privatize access to {anchor}, fracturing old alliances.",
            f"An omen says {anchor} will collapse unless a taboo secret is spoken aloud.",
            f"Refugees arrive seeking safety on {anchor}, straining scarce resources and trust.",
            f"An outlawed invention tied to {anchor} could end a centuries-old drought—if anyone dares use it.",
        ]
        return self.random.choice(conflicts)

    def _build_sensory_detail(self, anchor: str) -> str:
        senses = [
            f"The air tastes of copper and salt whenever stormlight grazes {anchor}.",
            f"Distant bells echo across {anchor}, their tones bending with the wind's mood.",
            f"Stone and lichen on {anchor} carry the scent of rain that never quite falls.",
            f"Footpaths etched into {anchor} glow faintly when secrets are spoken nearby.",
        ]
        return self.random.choice(senses)

    def _build_plot_progression(self, anchor: str) -> str:
        beats = [
            f"Someone offers illicit passage beyond {anchor}, demanding a story as payment.",
            f"A celebration is interrupted by an artifact revealing who truly commands {anchor}.",
            f"A lost map surfaces, implying {anchor} is only the first of many such places.",
            f"A rival claims heritage over {anchor}, forcing characters to pick a side under time pressure.",
        ]
        return self.random.choice(beats)

    # --- utility methods --------------------------------------------------------
    def _callback_line(self, topics: Sequence[str]) -> str:
        if not topics:
            return "Echoing your previous ideas; add a name or symbol to deepen the myth."
        elif len(topics) == 1:
            return f"Keep threading {topics[0]} through dialogue and set dressing."
        return f"Interlace {topics[0]} with {topics[1]} so your world feels causally linked."

    def _history_topics(self) -> List[str]:
        collected: List[str] = []
        for message in reversed(self.history[:-1]):
            if message.role != "user":
                continue
            for topic in self._extract_topics(message.content):
                if topic not in collected:
                    collected.append(topic)
            if len(collected) >= 3:
                break
        return collected

    def _collect_topics(self, prompt: str) -> List[str]:
        topics = self._extract_topics(prompt)
        if len(topics) < 2:
            for topic in self._history_topics():
                if topic not in topics:
                    topics.append(topic)
                if len(topics) >= 3:
                    break
        if topics:
            topics = [t for t, _ in sorted(
                [(topic, idx) for idx, topic in enumerate(topics)],
                key=lambda pair: (-len(pair[0]), pair[1]),
            )]
        return topics

    def _extract_topics(self, prompt: str) -> List[str]:
        tokens = re.findall(r"[A-Za-z]{4,}", prompt)
        filler = {"please", "rewrite", "about", "there", "would", "could", "should", "again", "these", "those", "their", "more", "give", "options", "conflict"}
        meaningful = [tok.lower() for tok in tokens if tok.lower() not in filler]
        seen = []
        for token in meaningful:
            if token not in seen:
                seen.append(token)
        return seen[:3]

    def _default_topics(self) -> List[str]:
        return [
            "a frontier town",
            "a forgotten archive",
            "a wandering caravan",
            "a storm-watching guild",
        ]

    def _weighted_choice(self, items: Sequence[tuple[int, str]]) -> str:
        total = sum(weight for weight, _ in items)
        pick = self.random.uniform(0, total)
        cumulative = 0.0
        for weight, value in items:
            cumulative += weight
            if pick <= cumulative:
                return value
        return items[-1][1]


__all__ = ["WorldbuildingAssistant", "ChatMessage"]
