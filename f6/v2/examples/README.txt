K0021B • F6
Packa upp båda filerna i samma mapp. Kör i terminalen där.
python -m pip install numpy pandas matplotlib scikit-learn
python f6.py
Skriptet skriver residualer.png och skriver över den vid omkörning. Normal körning visar utvecklingen men håller sluttestet stängt. Kör python f6.py --sluttest först när du har låst valet. I en notebook definierar du sluttest() i sista blocket och anropar själv funktionen när du är klar. Testat med scikit-learn 1.8.0. Behåll radordningen. Data är syntetiska.