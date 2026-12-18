namespace Store;

public record Cart(decimal Merchandise, decimal Shipping);
public record Quote(decimal Total);
public record Order(string Id, decimal Total);

public interface IOrders
{
    Order? Find(string id);
    void Save(Order order);
}

public static class Checkout
{
    public static Quote Preview(Cart cart) =>
        new(cart.Merchandise + cart.Shipping);

    public static Order Place(string id, Cart cart, IOrders orders)
    {
        if (orders.Find(id) is { } existing)
            return existing;

        var order = new Order(id, cart.Merchandise + cart.Shipping);
        orders.Save(order);
        return order;
    }
}
