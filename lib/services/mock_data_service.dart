import 'package:app/models/product.dart';

class MockDataService {
  static List<Product> getProducts() {
    return [
      Product(
        imageUrl: 'https://lh3.googleusercontent.com/aida-public/AB6AXuCWEpQ5t_F4yg543BeZzG-qC-8qISpojPnJkRoHx-2U1wy0M5njB6iWjNEbDwW7T7KdZT6JSDYgF_IFWpyoA50JFEy9XVeEsb3zS4oh-gy8FnLMARrkMfGdrBMhatu14thoyXOIgvB1jJRkwPETKi2s-TJzLiAY1NKaUWhs0m0VXQr5C8s6P7D2udKUncqlUkN3DXjP4KCNhWBr5VjF8TOsdJXdPWZ01QEed69Ct8QYf_xuB8tZ-pRBwAYCIf4YNcU2IDAiWq8K1w',
        name: '红色运动衣',
        sku: '123456',
        totalStock: 100,
        availableStock: 80,
        inTransitStock: 20,
      ),
      Product(
        imageUrl: 'https://lh3.googleusercontent.com/aida-public/AB6AXuAO4b1pOqgOFD8jP3d0s_Q5ZM64O3Vbv__DTXB_CzhKxcTMyrs8aSRmpQVulw2qZg29gEPHPWJCaarZd6QTo3ZL9hbRPWs8Fhr_37j0SLOCSxZveWDZlD9hKfXGFZsyLx1dQ6EENEP29mnjNA4Ko6xtVi884RB1zEypWTP9TSP2AjONHRTJZC-EjXZHvel01WrJ2o683H6wyrRE3SABV2WLnVclvdcsNksFx2JCX8-7usjsM7Typwx-w57J3iqQHb_M7fJr_FuIbA',
        name: '蓝色运动衣',
        sku: '789012',
        totalStock: 150,
        availableStock: 120,
        inTransitStock: 30,
      ),
    ];
  }
}
