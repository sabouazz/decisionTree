def best_split(X, y, feature):
    index = X.sort_values(feature).index
    sorted_y = y.reindex(index).rename('y')
    df = pd.DataFrame(sorted_y, columns=['y'], index=index)

    invex = index[::-1]
    df['y_inv'] = 1 - df['y']
    df['cumsum0_L'] = df['y_inv'].cumsum()
    df['cumsum1_R'] = df['y'].reindex(index=invex).cumsum()

    df['cumsum0_R'] = df['y'].cumsum()
    df['cumsum1_L'] = df['y_inv'].reindex(index=invex).cumsum()

    df['seq'] = range(1,len(df)+1)
    df['seq_rev'] = range(len(df), -0, -1)


    df['L0'] = df['cumsum0_L'] * df['seq'].pow(N - 1.0)
    df['R1'] = df['cumsum1_R'] * df['seq_rev'].pow(N - 1.0)

    df['L1'] = df['cumsum0_R'] * df['seq'].pow(N - 1.0)
    df['R0'] = df['cumsum1_L'] * df['seq_rev'].pow(N - 1.0)

    df['pure-01'] = df['L0'] + df['R1'].shift(-1, fill_value=0)
    df['pure-10'] = df['L1'] + df['R0'].shift(-1, fill_value=0)

    df['pure'] = df[['pure-01', 'pure-10']].max(axis=1)
    df['sign'] = df['pure-01'] > df['pure-10']
    
    pos = df['pure'].to_numpy().argmax()  
    split_idx = df.index[pos]
    threshold = X[feature].loc[split_idx]
    sign = df['sign'].iloc[pos]

    left_idx = df.index[:pos + 1]    
    right_idx = df.index[pos + 1:]

    return sign, threshold, left_idx, right_idx