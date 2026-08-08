class CommandExecutor:
    """Single ownership boundary for validation and command execution."""

    def execute(self, command):
        self.validate(command)
        return command.run()

    def execute_batch(self, commands):
        return [self.execute(command) for command in commands]

    def validate(self, command):
        if command is None:
            raise ValueError("command is required")
