from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Customer(models.Model):#顧客情報
    name = models.CharField(max_length=100)#charfield:文字列用のフィールド。

    def __str__(self):
        return self.name

class Sales(models.Model):#営業進捗管理
    #ForeignKeyで参照しているCustomerモデルの対象とするオブジェクトが消された場合、参照元は守られる
    customer = models.ForeignKey(Customer,on_delete=models.PROTECT)#参照先:Customer（上記モデル）
    #営業の進捗状況を記載
    progress = models.IntegerField(choices = [(0,"電話連絡済"),(1,"訪問済み"),(2,"契約書送付済み"),(3,"契約済み"),(4,"失注")])
    #上司がチェックしたかどうか(TrueかFalse)
    manager_checked = models.BooleanField(default = False)
    #備考
    memo = models.TextField()
    #上司はこのスタッフの選択肢には入ってこない。
    staff = models.ForeignKey(User,on_delete=models.PROTECT,limit_choices_to={"is_superuser":False})

    #self は Salesクラスから作られた“1件のデータ（インスタンス）”を指している
    #管理画面・選択欄・print・デバッグなどに、名前で表示される
    def __str__(self):
        return self.customer.name
