class AutoHealGenerator:

    def generate(self, strategy):

        return {

            "failure":
                strategy["failure"],

            "auto_heal_steps":
                list(
                    strategy["strategy"]
                )
        }