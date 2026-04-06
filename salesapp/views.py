from django.contrib.auth.mixins import LoginRequiredMixin#ログインしてないuserを弾くmixin
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from django.views.generic import ListView, DetailView, UpdateView, CreateView, DeleteView
from django.shortcuts import redirect#ショートカットの中にあるリダイレクト（別ページに移動）関数を使う。
from django.urls import reverse,reverse_lazy#reserveは、url名からurlを作る関数。
from  .models import Sales

# Create your views here.

class SalesListView(LoginRequiredMixin,ListView):
    template_name = 'list.html'
    model = Sales

@login_required #ラッパー。デコレーター。
def listview(request):
    object_list = Sales.objects.all()
    return render(request, 'list.html', {'object_list':object_list}) 
    

class SalesDetailView(LoginRequiredMixin, DetailView):
    template_name = 'detail.html'
    model = Sales

class SalesUpdateView(LoginRequiredMixin, UpdateView):
    template_name = 'update.html'
    model = Sales
    fields = ('customer','progress','manager_checked','memo','staff')
    success_url = reverse_lazy('list')#ページの更新が完了した時に、どのページに遷移するか指示する。


class SalesCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    template_name = 'create.html'
    model = Sales
    fields = ('customer','progress','manager_checked','memo','staff')
    success_url = reverse_lazy('list')
    success_message = "営業データが追加されました。"

class SalesDeleteView(LoginRequiredMixin, DeleteView):
    template_name = 'delete.html'
    model = Sales
    success_url = reverse_lazy('list')


def manager_check(request,pk):
    if request.user.is_superuser and request.method == "POST":#管理者ユーザか？リクエストの種類がpost通信か（ボタン押したとき）この２つの条件を満たした時に適用される。
        try:
            sales = Sales.objects.get(pk=pk)#Salesクラスに入っている、pkに一致する１件だけを取ってくる。。
        except Sales.DoesNotExist:#データが無かった場合
            pass#スルー
        else:
            sales.manager_checked = not sales.manager_checked#models.pyでデフォルトがFalseなんで、notで反転してる。
            sales.save()

            messages.success(request, "チェック状況が更新されました。")

    return redirect(reverse('list'))#リストのページで遷移する。
            
      
