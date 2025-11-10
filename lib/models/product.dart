class Product {
  final String imageUrl;
  final String name;
  final String sku;
  final int totalStock;
  final int availableStock;
  final int inTransitStock;

  Product({
    required this.imageUrl,
    required this.name,
    required this.sku,
    required this.totalStock,
    required this.availableStock,
    required this.inTransitStock,
  });
}
