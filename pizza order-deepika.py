import tkinter as tk
import pymysql
print("=======================")
print("PIZZA ORDERING SYSTEM")
print("=======================")
print()
'''
def orderid()
    for i in range(1:):
        print("Order ID: ",i)
        '''
#orderfile="orders.txt"

def connect_to_database():
    connection=pymysql.connect(
    host='localhost',
    user='root',
    password='edoxi',
    database='pizzaordersdb'
        )
    return connection
    
def display_msg(message,color):
    msg.config(text=message,fg=color)
    
def neworder():
    orderid=enter_id.get()
    customername=enter_cn.get()
    pizzatype=enter_pt.get()
    quantity=enter_q.get()

    if not customername or not pizzatype or not quantity:
        display_msg("All fields are required!","red")
        return
    

    try:
        connection=connect_to_database()
        cursor=connection.cursor()
        connection.begin()   #Start transaction
        cursor.execute("INSERT INTO orders(orderid,customername,pizzatype,quantity) VALUES(%s,%s,%s,%s)",(orderid,customername,pizzatype,quantity))
        display_msg("Order added successfully","green")
        connection.commit()    # Commit transaction
        #Clear the entry fields
        enter_id.delete(0,tk.END)
        enter_cn.delete(0,tk.END)
        enter_pt.delete(0,tk.END)
        enter_q.delete(0,tk.END)
        
        
    except Exception as e:
        if connection:
            connection.rollback()  # rollbackon error
        display_msg(f"Error: {e}","red")
    finally:
        if connection:
            connection.close()   #close connection

        

def vieworder():
    
    try:
        connection=connect_to_database()
        cursor=connection.cursor()
        connection.begin()
        cursor.execute("SELECT * from orders")
        connection.commit()
        orders=cursor.fetchall()
        
        print(orders)
        
        if not orders:
            ordertext.delete(1.0,tk.END)
            ordertext.insert(tk.END,"No orders found.","blue")
            
        else:
            ordertext.delete(1.0,tk.END)
            
            #print(orders)
            for order in orders:
                ordertext.insert(tk.END, f"Customer ID: {order[0]},Customer name: {order[1]},Pizza type: {order[2]},Quantity: {order[3]}\n")
            display_msg("Orders loaded successfully","green")
        
    except Exception as e:
        if connection:
            connection.rollback()
        print(f"An error occurred while viewing the order: {e}")
        
    finally:
        if connection:
            connection.close()


def delete(): 

    customerid=enter_id.get()
    if not customerid:
        display_msg("Customer id required to delete order!","red")
        return
    try:
        connection=connect_to_database()
        cursor=connection.cursor()
        connection.begin()
        cursor.execute("DELETE FROM Orders WHERE orderid=%s",(customerid,))
        connection.commit()
        if cursor.rowcount>0:
            display_msg(f"Order for {customerid} successfully deleted!","green")
        else:
            display_msg(f"No order for {customerid} found.","red")
        connection.commit()
        connection.close()
    except Exception as e:
        if connection:
            connection.rollback()
            
        display_msg(f"Error: {e}","red")
    finally:
        if connection:
            connection.close()

        
root=tk.Tk()
root.title("Pizza Ordering system")
root.geometry("400x450")

customerid=tk.Label(root,text="Customer ID: ")
customerid.pack(pady=10)

enter_id=tk.Entry(root,width=30)
enter_id.pack(pady=10)

customername=tk.Label(root,text="Customer name: ")
customername.pack(pady=10)

enter_cn=tk.Entry(root,width=30)
enter_cn.pack(pady=10)
        
pizzatype=tk.Label(root,text="Pizza type: ")
pizzatype.pack(pady=10)

enter_pt=tk.Entry(root,width=30)
enter_pt.pack(pady=10)

quantity=tk.Label(root,text="Quantity: ")
quantity.pack(pady=10)

enter_q=tk.Entry(root,width=30)
enter_q.pack(pady=10)

addorder=tk.Button(root,text="Add Order",command=neworder)
addorder.pack(pady=10)

vieworder=tk.Button(root,text="View Order",command=vieworder)
vieworder.pack(pady=10)

deleteorder=tk.Button(root,text="Delete Order",command=delete)
deleteorder.pack(pady=10)

msg=tk.Label(root,text="")
msg.pack(pady=10)

msg=tk.Label(root,text="Orders: ")
msg.pack(pady=10)

ordertext=tk.Text(root,width=90)
ordertext.pack(pady=10)

root.mainloop()
