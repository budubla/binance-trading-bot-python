def print_order_result(result):
    if "error" in result:
        print("\n❌ Order Failed")
        print("Reason:", result["error"])
    else:
        print("\n✅ Order Placed Successfully")
        print("Order ID :", result.get("orderId"))
        print("Symbol   :", result.get("symbol"))
        print("Status   :", result.get("status"))
        print("Side     :", result.get("side"))
        print("Type     :", result.get("type"))