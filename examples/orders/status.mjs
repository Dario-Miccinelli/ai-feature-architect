export function label({ status }) {
  if (status === "paid") return "Paid";
  if (status === "pending") return "Pending";
  return "Unknown";
}
