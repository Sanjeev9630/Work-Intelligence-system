class WorkflowRecommender:

    def recommend(
        self,
        target_pattern,
        target_industry,
        archetypes
    ):

        current = None

        for archetype in archetypes:

            if (
                archetype["pattern"]
                == target_pattern
                and
                archetype["industry"]
                == target_industry
            ):
                current = archetype
                break

        if not current:
            return None

        candidates = []

        for archetype in archetypes:

            if (
                archetype["industry"]
                != target_industry
            ):
                continue

            if (
                archetype["pattern"]
                == target_pattern
            ):
                continue

            better_success = (
                archetype["avg_success"]
                > current["avg_success"]
            )

            faster = (
                archetype["avg_duration"]
                < current["avg_duration"]
            )

            if better_success and faster:

                candidates.append(
                    archetype
                )

        if not candidates:
            return None

        candidates.sort(

            key=lambda x: (
                x["avg_success"],
                -x["avg_duration"]
            ),

            reverse=True
        )

        return candidates[0]