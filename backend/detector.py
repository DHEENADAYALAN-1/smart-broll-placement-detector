VISUAL_KEYWORDS = {
    "roastery": "location: coffee roastery",
    "hills": "location: hills",
    "road": "visual scene: road",
    "pine": "visual scenery: pine forests",
    "forests": "visual scenery: forests",
    "valley": "visual scenery: valley",
    "roasting": "visual action: roasting beans",
    "beans": "object: coffee beans",
    "entrance": "place: entrance",
    "pour-over": "object/action: pour-over coffee",
    "wooden deck": "location: wooden deck",
    "river": "visual scenery: river",
    "old town": "location: old town",
    "streets": "visual scene: streets",
    "vintage shops": "location/object: vintage shops",
    "mug": "object: ceramic mug",
    "stall": "location: small stall"
}

DIRECT_TO_CAMERA_KEYWORDS = [
    "welcome back",
    "channel",
    "subscribe",
    "ring the bell",
    "thanks so much for watching",
    "see you next time"
]

ABSTRACT_KEYWORDS = [
    "feel",
    "calm",
    "stress",
    "believer",
    "details",
    "reminds",
    "worth it",
    "honestly"
]

MAX_COVERAGE_RATIO = 0.40
MIN_GAP_SECONDS = 3.0


def is_direct_to_camera(text):
    text = text.lower()
    return any(keyword in text for keyword in DIRECT_TO_CAMERA_KEYWORDS)


def score_segment(segment):
    text = segment["text"].lower()

    if is_direct_to_camera(text):
        return None

    score = 0
    reasons = []

    for keyword, reason in VISUAL_KEYWORDS.items():
        if keyword in text:
            score += 2
            reasons.append(reason)

    for keyword in ABSTRACT_KEYWORDS:
        if keyword in text:
            score -= 1

    if score <= 0:
        return None

    return {
        "segment_id": segment["id"],
        "start": segment["start"],
        "end": segment["end"],
        "text": segment["text"],
        "score": score,
        "reason": ", ".join(reasons[:2])
    }


def has_min_gap(candidate, selected):
    for item in selected:
        gap_before = abs(candidate["end"] - item["start"])
        gap_after = abs(candidate["start"] - item["end"])

        if candidate["start"] >= item["end"] and gap_after < MIN_GAP_SECONDS:
            return False

        if item["start"] >= candidate["end"] and gap_before < MIN_GAP_SECONDS:
            return False

    return True


def detect_broll(transcript):
    duration = transcript["duration_seconds"]
    max_coverage = duration * MAX_COVERAGE_RATIO

    candidates = []

    for segment in transcript["segments"]:
        result = score_segment(segment)
        if result:
            candidates.append(result)

    candidates.sort(key=lambda x: x["score"], reverse=True)

    selected = []
    total_coverage = 0

    for candidate in candidates:
        segment_duration = candidate["end"] - candidate["start"]

        if total_coverage + segment_duration > max_coverage:
            continue

        if not has_min_gap(candidate, selected):
            continue

        selected.append(candidate)
        total_coverage += segment_duration

    selected.sort(key=lambda x: x["start"])

    return selected