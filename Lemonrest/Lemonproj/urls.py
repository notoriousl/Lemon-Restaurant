from django.urls import path
from . import views 

urlpatterns = [
    path('', views.home, name="home"),
    path('about', views.about, name="about"),
    path('menu', views.menu, name="menu"),
    path('order', views.order, name="order"),
    path("categories", views.CategoriesView.as_view()),
    path("menu-items", views.MenuItemsView.as_view()),
    path("menu-items/<int:pk>", views.SingleMenuItemView.as_view()),
    path("cart/menu-items", views.CartView.as_view()),
    path("orders", views.OrderView.as_view()),
    path('submit_order',views.submit_order,name="submit_order"),
    path("orders/<int:pk>", views.SingleOrderView.as_view()),
    path(
        "groups/manager/users",
        views.GroupViewSet.as_view(
            {"get": "list", "post": "create", "delete": "destroy"}
        ),
    ),
    path(
        "groups/delivery-crew/users",
        views.DeliveryCrewViewSet.as_view(
            {"get": "list", "post": "create", "delete": "destroy"}
        ),
    ),
]