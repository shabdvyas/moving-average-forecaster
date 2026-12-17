"""Moving average forecaster."""
def sma(data,window): return [sum(data[i-window+1:i+1])/window for i in range(window-1,len(data))]
def ema(data,alpha):
    out=[data[0]]
    for x in data[1:]: out.append(alpha*x+(1-alpha)*out[-1])
    return out
def wma(data,weights):
    w=sum(weights); return [sum(d*wt for d,wt in zip(data[i-len(weights)+1:i+1],weights))/w for i in range(len(weights)-1,len(data))]
def mape(actual,predicted):
    pairs=[(a,p) for a,p in zip(actual,predicted) if a]
    return round(100*sum(abs(a-p)/abs(a) for a,p in pairs)/len(pairs),2)
def demo():
    sales=[120,135,128,142,155,149,163,171,168,180,192,205]
    print("Sales:",sales)
    print("SMA(3):",[round(x,1) for x in sma(sales,3)])
    print("EMA(0.4):",[round(x,1) for x in ema(sales,0.4)])
    print("WMA forecast next:",round(wma(sales,[1,2,3])[-1],1))
    print("SMA backtest MAPE %:",mape(sales[3:],sma(sales,3)[:-1]))
if __name__=="__main__": demo()
