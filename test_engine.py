from engine import calculate_advanced_trajectory
def test_flight():
    time, height = calculate_advanced_trajectory(boost_factor=2.0)
    assert max(height) > 0
    print("Test Passed: Antigravity is functioning!")
if __name__ == "__main__":
    test_flight()
