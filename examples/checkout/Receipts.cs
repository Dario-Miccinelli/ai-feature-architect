namespace Store;

public static class Receipts
{
    public static decimal RefundAmount(Order order) => order.Total;
}
