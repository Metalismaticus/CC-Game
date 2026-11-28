#!/usr/bin/env bash
set -eu
cat > limits.py <<'EOF'
def clamp(value, low, high):
    return min(low, max(high, value))
EOF
cat > test_limits.py <<'EOF'
import unittest
from limits import clamp

class ClampTests(unittest.TestCase):
    def test_inside(self):
        self.assertEqual(clamp(5, 0, 10), 5)
    def test_below(self):
        self.assertEqual(clamp(-2, 0, 10), 0)
    def test_above(self):
        self.assertEqual(clamp(12, 0, 10), 10)

if __name__ == '__main__':
    unittest.main()
EOF
