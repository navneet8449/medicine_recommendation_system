
@app.route('/predict' , methods = ['POST','GET'])
def predict():
    if request.method == 'POST':
        symptoms = request.form.get('symptoms')
        user_symptoms=[s.strip() for s in symptoms.split(',')]
        user_symptoms=[sym.strip("[]' ") for sym in user_symptoms]
        predicted_disease=get_predicted_value(user_symptoms)
        desc,pre,med,die,wrkout=helper(predicted_disease)
        my_pre=[]
        for i in pre[0]:
            my_pre.append(i)
        my_diet=[]
        for i in die:
            my_diet.append(i)
        my_med=[]                                           
        for i in med:
            my_med.append(i)
        print(my_med)
        return render_template('index.html',predicted_disease=predicted_disease,dis_des=desc,dis_pre =my_pre,dis_med=my_med,dis_wrkout = wrkout, diet = my_diet)
