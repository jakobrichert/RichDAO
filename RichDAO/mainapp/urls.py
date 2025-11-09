from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),

    # DAO URLs
    path("dao/create/", views.create_dao, name="create_dao"),
    path("dao/<int:dao_id>/", views.dao_detail, name="dao_detail"),
    path("dao/<int:dao_id>/join/", views.join_dao, name="join_dao"),

    # Proposal URLs
    path("dao/<int:dao_id>/proposal/create/", views.create_proposal, name="create_proposal"),
    path("proposal/<int:proposal_id>/", views.proposal_detail, name="proposal_detail"),

    # Bounty URLs
    path("dao/<int:dao_id>/bounty/create/", views.create_bounty, name="create_bounty"),
    path("bounties/", views.bounty_list, name="bounty_list"),

    # Asset URLs
    path("assets/", views.assets, name="assets"),
    path("assets/create/", views.create_asset, name="create_asset"),
]
