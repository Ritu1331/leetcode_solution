class Solution(object):
    def flipLights(self, n, presses):
        """
        :type n: int
        :type presses: int
        :rtype: int
        """
        # No button pressed: all bulbs remain OFF
        if presses == 0:
            return 1

        # Only first 6 bulbs are needed
        n = min(n, 6)

        # Initially all bulbs are OFF
        start = (0,) * n

        # Current level contains possible bulb states
        current = {start}

        # Perform exactly 'presses' operations
        for _ in range(presses):

            # Store states generated at the next level
            next_states = set()

            # Try every button on every current state
            for state in current:

                for button in range(4):

                    # Convert tuple into a list to modify bulbs
                    new_state = list(state)

                    # Check every bulb
                    for i in range(n):

                        # Button 1: Toggle all bulbs
                        if button == 0:
                            new_state[i] ^= 1

                        # Button 2: Toggle even-positioned bulbs
                        elif button == 1 and (i + 1) % 2 == 0:
                            new_state[i] ^= 1

                        # Button 3: Toggle odd-positioned bulbs
                        elif button == 2 and (i + 1) % 2 == 1:
                            new_state[i] ^= 1

                        # Button 4: Toggle positions 1, 4, 7...
                        elif button == 3 and (i + 1) % 3 == 1:
                            new_state[i] ^= 1

                    # Store the new state (duplicates removed automatically)
                    next_states.add(tuple(new_state))

            # Move to the next BFS level
            current = next_states

        # Count unique final configurations
        return len(current)
        