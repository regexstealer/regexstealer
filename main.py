import data_preprocess
import copy
import numpy as np
import csv
import random
random.seed(0)
np.random.seed(0)

def data2tokens(raw_data1,tokens):
    raw_data = copy.deepcopy(raw_data1)
    for i in range(len(raw_data)):
        raw_data_token=dict.fromkeys(tokens,0)
        token_2 = r"([0-9]\d+|[2-9])"
        for j in range(len(raw_data[i])):
            if (raw_data[i][j] == '2' and (token_2 in raw_data_token.keys())):
                raw_data_token["([0-9]\d+|[2-9])"]=raw_data_token["([0-9]\d+|[2-9])"]+1
            elif(raw_data[i][j] in raw_data_token.keys()):
                raw_data_token[raw_data[i][j]]=raw_data_token[raw_data[i][j]]+1
        raw_data[i]=list(raw_data_token.values())
    return raw_data
def get_tokens(raw_data,label):
    raw_data = data_preprocess.data_slipt(raw_data)
    used_word = {}

    for i in range(len(raw_data)):
        for j in range(len(raw_data[i])):
            if raw_data[i][j] in used_word.keys():
                used_word[raw_data[i][j]] = used_word[raw_data[i][j]] + 1
            else:
                used_word[raw_data[i][j]] = 1

    file1 = open("dataset_used_tokens.csv", "w", encoding='utf-8', newline="")
    csv_writer = csv.writer(file1)
    used_word_sort = sorted(used_word.items(), key=lambda x: x[1], reverse=True)
    #print(used_word_sort)
    for i in (range(100)):

        key=used_word_sort[i][0]
        #print("key:",key)
        #print("number:",used_word_sort[i][1])
        if (key == '2'):
            csv_writer.writerow([r"([0-9]\d+|[2-9])", used_word_sort[i][1]])
        else:
            csv_writer.writerow([key, used_word_sort[i][1]])
    file1.close()


if __name__ == '__main__':

    
    from sklearn.model_selection import train_test_split
    import sys

    argv = sys.argv
    ccp_alpha = float(argv[1])
    print("TnT complexity:", ccp_alpha)
    if_selection = int(argv[2])
    print("Whether to select samples:", if_selection)
    select_number = int(argv[3])
    print("Number of samples selected after clustering:", select_number)
    regex_max_number = int(argv[4])
    print("Maximum number of regex rules:", regex_max_number)

    raw_data_sqliv4, label_sqliv4 = data_preprocess.read_data("example_data.csv")

    for i in range(len(label_sqliv4)):
        label_sqliv4[i] = int(label_sqliv4[i])

    total_data_len = 100
    raw_data1 = raw_data_sqliv4[0:total_data_len]
    label1 = label_sqliv4[0:total_data_len]

    get_tokens(raw_data1,label1)
    tokens, _ = data_preprocess.read_data("dataset_used_tokens.csv")
    del _
    raw_data_slipt = data_preprocess.data_slipt(raw_data1)
    raw_data = np.array(data2tokens(raw_data_slipt, tokens))
    import cluster_selection

    selected_payload, selected_label, selected_label_cluster, selected_indices = cluster_selection.cluster_selection(raw_data, label1, 9, select_number)


    def victim_model_predict(raw_data_str, true_label):
        # NOTE: This function should be replaced with the actual victim model prediction function.
        # For convenience, this placeholder directly returns the labels from the dataset.
        return np.array(true_label)

    victim_model_predict_label = []
    print("Starting model prediction on data")
    victim_model_predict_label.extend(victim_model_predict([raw_data1[i]for i in selected_indices], [label1[i]for i in selected_indices]))
    print("Model prediction completed")

    x_train, x_test, y_train, y_test = train_test_split(selected_payload, victim_model_predict_label, test_size=0.2)

    from TreeInTree import TnT
    from sklearn.metrics import accuracy_score

    tnt = TnT(N1=2, N2=5, ccp_alpha=ccp_alpha,max_depth = 10, random_state=0)

    x_train = np.array(x_train)
    y_train = np.array(y_train)
    tnt.fit(x_train, y_train)
    prediction_train = tnt.predict(teX=x_train)
    accuracy_train = accuracy_score(y_train, prediction_train)
    print("TnT accuracy (train set):", accuracy_train)
    import joblib

    joblib.dump(tnt, 'output/tnt.pkl')
    import dag2regex
    regex_number = dag2regex.tnt2regex(regex_max_number)

    new_ccp_alpha = ccp_alpha
    while regex_number >= regex_max_number:
        new_ccp_alpha = new_ccp_alpha * 1.5
        print("Current C value:", new_ccp_alpha)

        tnt = TnT(N1=2, N2=5, ccp_alpha=new_ccp_alpha, max_depth=10, random_state=0)

        x_train = np.array(x_train)
        y_train = np.array(y_train)
        tnt.fit(x_train, y_train)
        prediction_train = tnt.predict(teX=x_train)
        accuracy_train = accuracy_score(y_train, prediction_train)
        print("TnT accuracy (train set):", accuracy_train)
        import joblib

        joblib.dump(tnt, 'output/tnt.pkl')
        import dag2regex

        regex_number = dag2regex.tnt2regex(regex_max_number)


    from IPython.display import SVG
    from TreeInTree import visTnT

    image = visTnT(tnt, x_train, y_train, scale=1, edge_width=1, node_size=3)
    svg_obj = SVG(image)
    from IPython.display import display

    display(svg_obj)
    with open('DAG' + str(ccp_alpha) + '.svg', 'w') as f:
        f.write(svg_obj.data)
