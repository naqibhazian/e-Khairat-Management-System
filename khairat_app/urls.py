from django.urls import path 
from . import views 

urlpatterns = [
    path("",views.index, name="index"),
    path("pendaftaran/",views.pendaftaran_ahli, name="pendaftaran"),

    path("login/",views.login_view, name="login"),

    path("ajk_dashboard/",views.ajk_dashboard, name="ajk_dashboard"),

    path("chairman/",views.chairman, name="chairman"),
    path("chairman_profile/",views.chairman_profile, name="chairman_profile"),
    #path("chairman/<str:ChairmanName>/", views.chairman, name="chairman"),

    path('manage_ajk/', views.manage_ajk, name='manage_ajk'),
    path('delete_ajk/<str:AjkID>/', views.delete_ajk, name='delete_ajk'),
    
    path('logout/', views.logout, name='logout'),

    path('senarai_ahli/', views.senarai_ahli, name='senarai_ahli'),
    path('ajk/senarai_ahli/', views.senarai_ahli, name='senarai_ahli'),

    path('ajk_profile/<str:AjkID>/', views.ajk_profile, name='ajk_profile'),

    path('ahli_profile/', views.ahli_profile, name='ahli_profile'),

    path('update_tanggungan/<str:nokp>/', views.update_tanggungan, name='update_tanggungan'),

    path('ahli/tanggungan/', views.ahli_tanggungan, name='ahli_tanggungan'),
    path('ahli/bayaran/', views.ahli_bayaran, name='ahli_bayaran'),

    path('ahli/tanggungan/tambah/', views.add_tanggungan, name='add_tanggungan'),

    path('approve_ahli/<str:nokp_ahli>/', views.approve_ahli, name='approve_ahli'),
    path('reject_ahli/<str:nokp_ahli>/', views.reject_ahli, name='reject_ahli'),

    path('senarai_tanggungan/', views.senarai_tanggungan, name='senarai_tanggungan'),

    path('ajk_pengurusan_pembayaran/', views.ajk_pengurusan_pembayaran, name='ajk_pengurusan_pembayaran'),

    path('mark_ahli_deceased/<str:nokp_ahli>/', views.mark_ahli_deceased, name='mark_ahli_deceased'),

    path('ajk/kematian/', views.ajk_pengurusan_kematian, name='ajk_pengurusan_kematian'),

    path('kematian/selesai/', views.kematian_selesai, name='kematian_selesai'),

    path('tanggungan/<str:nokp>/deceased/', views.mark_tanggungan_deceased, name='mark_tanggungan_deceased'),
    path('kematian/save/', views.kematian_save, name='kematian_save'),

    path('ahli/approve/<str:nokp_ahli>/', views.approve_ahli, name='approve_ahli'),
    path('ahli/reject/<str:nokp_ahli>/', views.reject_ahli, name='reject_ahli'),

    path('c_senarai_ahli/', views.c_senarai_ahli, name='c_senarai_ahli'),
    path('delete_ahli/<str:nokp_ahli>/', views.delete_ahli, name='delete_ahli'),

    path('c_senarai_tanggungan/', views.c_senarai_tanggungan, name='c_senarai_tanggungan'),

    path('delete_tanggungan/<str:nokp>/', views.delete_tanggungan, name='delete_tanggungan'),

    path('c_bayaran/', views.c_bayaran, name='c_bayaran'),
    path('c_Pkematian/', views.c_Pkematian, name='c_Pkematian'),

    path('chairman/senarai_ahli/', views.c_senarai_ahli, name='c_senarai_ahli'),

    path('kematian/delete/<int:kematian_id>/', views.kematian_delete, name='kematian_delete'),
]