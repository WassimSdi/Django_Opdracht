from django.shortcuts import render

def bereken_view(request):
    context = {}  # Start met een lege context dictionary
    
    if request.method == 'POST':
        try:
            vaste_kosten_str = request.POST.get('vaste_kosten', '0')
            winst_marge_str = request.POST.get('winst_marge', '0')
            
            # Converteer de inputs naar getallen (float)
            vaste_kosten = float(vaste_kosten_str)
            winst_marge = float(winst_marge_str)

            # De berekeningen (jouw 2 outputs)
            if winst_marge > 0:
                # Output 1: Break-even punt (aantal producten)
                break_even_punt_aantal = vaste_kosten / winst_marge
                
                # Output 2: Totale omzet bij break-even (simpele aanname: verkoopprijs = winstmarge)
                break_even_omzet = break_even_punt_aantal * winst_marge 
                
                # Voeg de resultaten toe aan de context om ze te tonen op de pagina
                context['resultaat1'] = f"U moet {break_even_punt_aantal:.2f} producten verkopen om break-even te zijn."
                context['resultaat2'] = f"De totale omzet op dat punt is € {break_even_omzet:.2f}."
            else:
                context['error'] = "De winstmarge moet groter dan nul zijn."

        except (ValueError, TypeError):
            context['error'] = "Voer alstublieft geldige getallen in."

    return render(request, 'scientific_app/bereken_form.html', context)