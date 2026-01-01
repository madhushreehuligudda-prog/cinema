from cinema_revenue import calculate_average, profit_category

def test_average_ticket_price():
    prices = [100, 200, 300]
    assert calculate_average(prices) == 200

def test_average_empty_list():
    prices = []
    assert calculate_average(prices) == 0

def test_loss_category():
    revenue = 8000
    assert profit_category(revenue) == "Loss"

def test_average_profit_category():
    revenue = 20000
    assert profit_category(revenue) == "Average Profit"

def test_high_profit_category():
    revenue = 50000
    assert profit_category(revenue) == "High Profit"