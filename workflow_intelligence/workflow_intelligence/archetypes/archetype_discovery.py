class ArchetypeDiscovery:

    def discover_archetypes(self, patterns):
        archetypes = []
        for key, metrics in patterns.items():
            industry = key[0]
            workflow_pattern = key[1]
            archetypes.append({
                "industry": industry,
                "pattern": workflow_pattern,
                "frequency": metrics["frequency"],
                "avg_success": metrics["avg_success"],
                "avg_duration": metrics["avg_duration"]
            })

        return sorted(
            archetypes,
            key=lambda x: x["frequency"],
            reverse=True
        )