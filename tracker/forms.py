from django.forms import ModelForm, DateInput, Textarea
from tracker.models import DDSRecord


class DDSRecordForm(ModelForm):
    class Meta:
        model = DDSRecord
        fields = ["custom_date", "status", "type", "category", "subcategory", "amount", "comment"]

        widgets = {
            'custom_date': DateInput(attrs={'type': 'date'}),
            'comment': Textarea(attrs={'rows': 3}),}

    def __init__(self, *args, **kwargs):
        super(DDSRecordForm, self).__init__(*args, **kwargs)

        self.fields["custom_date"].widget.attrs.update({"class": "form-control", "placeholder": "Введите дату записи"})

        self.fields["status"].widget.attrs.update({"class": "form-control", "placeholder": "Введите статус"})

        self.fields["type"].widget.attrs.update({"class": "form-control", "placeholder": "Укажите тип"})

        self.fields["category"].widget.attrs.update({"class": "form-control", "placeholder": "Укажите категорию"})

        self.fields["subcategory"].widget.attrs.update({"class": "form-control", "placeholder": "Укажите подкатегорию"})

        self.fields["amount"].widget.attrs.update({"class": "form-control", "placeholder": "Укажите сумму"})

        self.fields["comment"].widget.attrs.update({"class": "form-control", "placeholder": "Укажите комментарий"})