
class ModelBasedVacuumAgent:

    def __init__(self):
        # Internal model of the environment
        self.model = {
            'A': 'Unknown',
            'B': 'Unknown'
        }

        self.location = 'A'

    def perceive(self, environment):
        # Observe the current room
        status = environment[self.location]

        # Update internal model
        self.model[self.location] = status

        return status

    def act(self, environment):

        status = self.perceive(environment)

        # If current room is dirty, clean it
        if status == 'Dirty':
            print("Action: Suck")
            environment[self.location] = 'Clean'
            self.model[self.location] = 'Clean'

        # If current room is clean, move to another room
        else:
            if self.location == 'A':
                self.location = 'B'
                print("Action: Move Right")
            else:
                self.location = 'A'
                print("Action: Move Left")

        print("Current Location:", self.location)
        print("Internal Model:", self.model)
        print("------------------------")


# Environment
environment = {
    'A': 'Dirty',
    'B': 'Dirty'
}

# Create agent
agent = ModelBasedVacuumAgent()

# Run the agent
for i in range(6):
    print("Step:", i + 1)
    agent.act(environment)

print("Final Environment:", environment)
