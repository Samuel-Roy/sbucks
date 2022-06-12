from django import forms

class DepositForm(forms.Form):
    deposit_amount_aud = forms.IntegerField(
        min_value=1,
        widget=forms.NumberInput(
            attrs={
                'class':'form-control',
                'oninput': 'this.value = Math.round(this.value);',
                'placeholder': 'Amount Deposited'
            }
        )
    )