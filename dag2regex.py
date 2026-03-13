# -*-  coding: utf-8 -*-
import copy
import math
import string


class dagtoregex:
    def __init__(self, rules_max_number = float('inf')):
        self.times = 0
        self.rules_number = 0
        self.rules_max_number = rules_max_number
        self.meta_chars = ['\\', '^', '$', '*', '+', '?', '}', '{', ':', ')', '(', ']', '[', '.', '|']
        meta_chars_python = ['\"']
        self.meta_chars.extend(meta_chars_python)
        self.escaped_metacharacters = []
        for i in range(len(self.meta_chars)):
            self.escaped_metacharacters.append("\\" + self.meta_chars[i])



    def dag_to_code(self, tree, feature_names):
        tree_ = tree.graph
        feature_name = feature_names
        print("rules_max_number:",self.rules_max_number)

        class word_regex():
            def __init__(self,feature,min_nu=-1,max_nu=-1):
                self.feature=copy.deepcopy(feature)
                self.min_nu=copy.deepcopy(min_nu)
                self.max_nu=copy.deepcopy(max_nu)
        def ifrule_to_re(if_to_re_list1,label):
            if_to_re_list2 = copy.deepcopy(if_to_re_list1)
            list1=[]
            features=[]
            for i in range(len(if_to_re_list2)):
                if if_to_re_list2[i].feature in self.meta_chars:
                    if_to_re_list2[i].feature="\\"+if_to_re_list2[i].feature
                if if_to_re_list2[i].feature not in features:
                    list1.append(if_to_re_list2[i])
                    features.append(if_to_re_list2[i].feature)
                else:
                    for j in range(len(list1)):
                        if list1[j].feature == if_to_re_list2[i].feature:
                            break
                    if list1[j].min_nu < if_to_re_list2[i].min_nu:
                        list1[j].min_nu = if_to_re_list2[i].min_nu
                    if((list1[j].max_nu > if_to_re_list2[i].max_nu and if_to_re_list2[i].max_nu!=-1) or (list1[j].max_nu==-1)):
                        list1[j].max_nu = if_to_re_list2[i].max_nu
            regex_str=[]
            for i in range(len(list1)):
                if(list1[i].min_nu!=-1 and list1[i].max_nu!=-1 and (list1[i].max_nu < list1[i].min_nu) ):
                    return 0
            for i in range(len(list1)):

                if (list1[i].min_nu != -1 and list1[i].max_nu != -1 ):

                    if((list1[i].feature in string.punctuation) or (list1[i].feature in self.escaped_metacharacters)):
                        regex_str1 = "    patter{}=r\"^((((?!({})).)*)({})){{{},{}}}(((?!({})).)*)$\"".format(
                            i, list1[i].feature, list1[i].feature, list1[i].min_nu, list1[i].max_nu, list1[i].feature
                        )
                    else:
                        regex_str1= "    patter{}=r\"^((((?!(\\b{}\\b)).)*)(\\b{}\\b)){{{},{}}}(((?!(\\b{}\\b)).)*)$\"".format(
                            i,list1[i].feature,list1[i].feature,list1[i].min_nu,list1[i].max_nu,list1[i].feature
                        )
                    regex_str.append(regex_str1)
                elif(list1[i].max_nu==0 and list1[i].min_nu==-1):
                    if((list1[i].feature in string.punctuation) or (list1[i].feature in self.escaped_metacharacters)):
                        regex_str1 = "    patter{}=r\"^((?!({})).)*$\"".format(i, list1[i].feature)
                    else:
                        regex_str1="    patter{}=r\"^((?!(\\b{}\\b)).)*$\"".format(i,list1[i].feature)
                    regex_str.append(regex_str1)
                elif (list1[i].max_nu > 0 and list1[i].min_nu == -1):
                    if((list1[i].feature in string.punctuation) or (list1[i].feature in self.escaped_metacharacters)):
                        regex_str1 = "    patter{}=r\"^((((?!({})).)*)({})){{0,{}}}(((?!({})).)*)$\"".format(
                            i, list1[i].feature, list1[i].feature, list1[i].max_nu, list1[i].feature
                        )
                    else:
                        regex_str1 = "    patter{}=r\"^((((?!(\\b{}\\b)).)*)(\\b{}\\b)){{0,{}}}(((?!(\\b{}\\b)).)*)$\"".format(
                            i, list1[i].feature, list1[i].feature, list1[i].max_nu,list1[i].feature
                        )
                    regex_str.append(regex_str1)
                elif(list1[i].max_nu==-1 and list1[i].min_nu!=-1):
                    if((list1[i].feature in string.punctuation) or (list1[i].feature in self.escaped_metacharacters)):
                        regex_str1 = "    patter{}=r\"^((((?!({})).)*)({})){{{},}}(((?!({})).)*)$\"".format(
                            i, list1[i].feature, list1[i].feature, list1[i].min_nu, list1[i].feature
                        )
                    else:
                        regex_str1 = "    patter{}=r\"^((((?!(\\b{}\\b)).)*)(\\b{}\\b)){{{},}}(((?!(\\b{}\\b)).)*)$\"".format(
                            i, list1[i].feature, list1[i].feature, list1[i].min_nu,list1[i].feature
                        )
                    regex_str.append(regex_str1)
                else:
                    print(list1[i].feature,list1[i].min_nu,list1[i].max_nu)
            file = open("regex_rule.py", 'a+', encoding='utf-8')
            for i in range(len(regex_str)):
                print(regex_str[i],file=file)
            if_str="    if("+" and ".join("(re.search(patter{},data)!=None)".format(i) for i in range(
                len(regex_str)) )+"):\n        return result+"+str(label)+","+str(self.times)
            if label == 1:
                self.rules_number = self.rules_number+1
            print(if_str,file=file)
            file.close()

        def recurse(node, depth, threshold_list, if_to_re_list):
            indent = "    " * depth

            if node.feature_index != None and self.rules_number < self.rules_max_number:
                name = feature_name[node.feature_index]
                threshold = node.threshold
                while(len(threshold_list)>depth-1):
                    threshold_list.pop()
                    if_to_re_list.pop()
                if (name == "\\"):
                    name="\\\\"
                threshold_list.append("(x[\""+str(name)+"\"]<="+str(threshold)+") and ")

                int_threshold=int(threshold)
                if (int_threshold-threshold)==0:
                    int_threshold=int_threshold
                regex1=word_regex(name,max_nu=int_threshold)
                if_to_re_list.append(regex1)
                recurse(node.left, depth + 1, threshold_list,if_to_re_list)
                while (len(threshold_list) > depth - 1):
                    threshold_list.pop()
                    if_to_re_list.pop()
                threshold_list.append("(x[\""+str(name)+"\"]>"+str(threshold)+") and ")
                int_threshold=math.ceil(threshold)
                if (int_threshold-threshold)==0:
                    int_threshold=int_threshold+1
                regex2 = word_regex(name, min_nu=int_threshold)
                if_to_re_list.append(regex2)
                recurse(node.right, depth + 1, threshold_list,if_to_re_list)
            elif self.rules_number < self.rules_max_number:
                self.times = self.times+1
                ifrule_to_re(if_to_re_list, node.label)

        threshold_list=[]
        if_to_re_list_begin=[]
        file = open("regex_rule.py", 'a+', encoding='utf-8')
        print("import re", file=file)
        print("def regex_rule(data):", file=file)
        print("    result=0", file=file)
        file.close()
        recurse(tree_, 1, threshold_list,if_to_re_list_begin)

def tnt2regex(rules_max_number = float('inf')):
    import joblib
    import data_preprocess
    clf2 = joblib.load('output/tnt.pkl')
    tokens, _ = data_preprocess.read_data("dataset_used_tokens.csv")
    del _
    file = open("regex_rule.py", "w", encoding='utf-8')
    file.close()
    print("---------------begin-----------")

    dagtoregex1 = dagtoregex(rules_max_number = rules_max_number)
    dagtoregex1.dag_to_code(clf2, tokens)
    print("---------------end-------------")
    print("dagtoregex1.rules_number:", dagtoregex1.rules_number)
    file = open("regex_rule.py", "a+", encoding='utf-8')
    print("    return result,{}".format(str(dagtoregex1.times + 1)), file=file)
    file.close()
    return dagtoregex1.rules_number



if __name__ == '__main__':
    tnt2regex()