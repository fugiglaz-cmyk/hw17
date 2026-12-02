"""Ticket booking orchestration with injected gateways."""
class PaymentGateway:
    """External payment interface."""
    def process_payment(self, amount: float) -> bool: raise NotImplementedError
class EmailService:
    """External email interface."""
    def send_confirmation(self, email: str) -> bool: raise NotImplementedError
class TicketService:
    """Book tickets, charge once, send confirmation, and roll back on failure."""
    def __init__(self, payment:PaymentGateway, email:EmailService, inventory:dict[int,int]):
        self.payment=payment; self.email=email; self.inventory=inventory; self.bookings={}; self._next_id=1
    def book_ticket(self,user:str,ticket_id:int,quantity:int=1)->dict:
        """Book requested seats; restore inventory if payment or email fails."""
        if quantity<=0: raise ValueError("Quantity must be positive")
        if self.inventory.get(ticket_id,0)<quantity: raise ValueError("Tickets unavailable")
        # Reserve inventory first, restoring it on any downstream failure.
        self.inventory[ticket_id]-=quantity
        booking={"id":self._next_id,"user":user,"ticket_id":ticket_id,"quantity":quantity,"status":"pending","paid":False}
        self._next_id+=1; self.bookings[booking["id"]]=booking
        try:
            paid=self.payment.process_payment(quantity*100)
            if not paid: raise RuntimeError("Payment declined")
            booking["paid"]=True; booking["status"]="confirmed"
            sent=self.email.send_confirmation(user)
            if not sent: raise RuntimeError("Email delivery failed")
            return booking.copy()
        except Exception:
            # Refund call would be added for real gateways; this demo avoids retries/recharges.
            self.inventory[ticket_id]+=quantity; booking["status"]="cancelled"; booking["paid"]=False
            raise
