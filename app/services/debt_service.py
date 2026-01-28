from typing import List, Dict

class DebtService:
    @staticmethod
    def calculate_balances(expenses: List[Dict], splits: List[Dict]) -> Dict[str, float]:

        balances = {}


        for exp in expenses:
            p_id = str(exp['payer_id'])

            amount = float(exp['amount'])
            balances[p_id] = balances.get(p_id, 0.0) + amount


        for s in splits:
            u_id = str(s['user_id'])
            amount = float(s['amount'])
            balances[u_id] = balances.get(u_id, 0.0) - amount

        return balances

    @staticmethod
    def get_simplified_debts(balances: Dict[str, float]):

        debtors = [] 
        creditors = []


        for user_id, amount in balances.items():

            if amount < -0.01:
                debtors.append({'id': user_id, 'amount': abs(amount)})
            elif amount > 0.01:
                creditors.append({'id': user_id, 'amount': amount})

        transactions = []
        d = 0 
        c = 0 
        

        while d < len(debtors) and c < len(creditors):
            debtor = debtors[d]
            creditor = creditors[c]
            
    
            pay_amount = min(debtor['amount'], creditor['amount'])
            
  
            transactions.append({
                "from": debtor['id'],
                "to": creditor['id'],
                "amount": round(pay_amount, 2)
            })
            

            debtor['amount'] -= pay_amount
            creditor['amount'] -= pay_amount

            if debtor['amount'] < 0.01: 
                d += 1

            if creditor['amount'] < 0.01: 
                c += 1
            
        return transactions