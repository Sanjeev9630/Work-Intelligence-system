class OpportunityAnalyzer:

    def analyze(self, pattern):

        MANUAL_STEPS = {
            "spreadsheet",
            "copy_paste",
            "csv_export",
            "manual_review"
        }
        manual_handoffs = sum(step in MANUAL_STEPS for step in pattern)

        duplicate_steps = (len(pattern) != len(set(pattern)))

        score = 0

        score += manual_handoffs * 25

        if duplicate_steps:
            score += 30

        score = min(score, 100)

        return {
            "manual_handoffs": manual_handoffs,
            "duplicate_steps": duplicate_steps,
            "automation_potential": score,
            "reason": self._reason(manual_handoffs,duplicate_steps)
        }

    def _reason(self, handoffs, duplicates):

        reasons = []

        if handoffs:
            reasons.append(f"{handoffs} manual transfers")

        if duplicates:
            reasons.append("duplicate actions")

        return ", ".join(reasons)