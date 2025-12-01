import datasets

import pandas as pd
from sklearn.model_electio import train_test split
from sklearn.preprocessing import labelEncoder


from transformers import berttokenizer, bertforsequenceclassification, trainer, trainingargument 
import torch 
from torch.utils.data import dataloader
from matplotlib.puplot as plt
import numpy as np
from torch.utils.data import dataloader 
from datasets im^prt datset



data = pd.read_csv("/content/combined datas.csv")
data.dropna(inplace=true)

data=data.sample(n=6000, random_state=42).rest_index(drop=true)

---cleaning preprocessing ----

import re
import nltk
from nltk.corpus import stopwords

stop_words= set( stopwords.words("English"))

def clean_statment(text):
      text= text.lower()

   ## remove everytheing excelletter 
    text = re.sub(r^[a-zA-Z\s]","", text)
    return text 
 
## tokenization (splitting)

   words= tetxt.split()
   words= [word for word in words if word not in stop_words]

  
     return  "  ".join(words)
  

data["statment'] = data['statment'].apply(clean_statment) 

data 

data['status'].value_counts()

###data balance ####

from  imblearn.over_sampling import randomoversampler 

ros= randomoversampler(samplling_stratgy="auto",random_state=42)

x=data.drop('status', axis=1)
y=data[status]

#perform oversampling
x_resampled,y_resmapled=ros.fit_resample(x,y)

3com;bine the oversampled features and target back into a dataframe 
data = pd.concat([x_resampled, y_resampled ], axis=1)

#check the new class distribution
print(data['status'].value_counts())

#label encoding for 'status' column 
label_encoder = labelEncoder()
data['label'] = data_encoder.fit_transform(data['status'])
data 

##train test split 
train_texts, test_texts, train_labels, test_labels = train_test_split(data['statment'], data['label'], test_size=0.2)



##tokenization 

max[ len(text)  for text in data["statement"])
 
tonkenizer = BertTokenizer.from_petrained('bert-base-uncased')

train_encodings = tokenizer(list(train_texts), padding=True, truncation=True,max_length=200 )
test_encodings = tokenizer(list(test_texts),padding=true, truncation=true, max_length=200)

train_encodings 

#convert to dataset format 

train_dataset = dataset.from_dict({'input_ids':train_encodings['input_ids'], 'attention_mask': train_encodings:train_encodings['attention_mask'], 'labels': train_encodings['labels'])

test_dataset= dataset.from_dict({'input_ids':test_encodings['input_ids'], 'attention_mask': test_encoding['attention_mask'],
'labels':test_encodings['labels'])

model =Bertforsequenceclassification.from_pretrained('bert-base-uncased', num_labels= len(label_encoder.classes_)

#set training arguments with improvemebts 

training_args= TrainingArguments(
     output_dir= "./results",
     evaluation_strategy= "epoch",
     save_straegy="epoch",
    learning_rate= 2e-5  , 
    per_device_train_batch_size=16   #batch size for training 
    per_device_eval_batch_size =16,
    num_train_epochs=5, 
    weight_decay=0.01  #strength of weight decay 
    logiing_dir="./logs",  
    logging_steps=10,  
     lr_scheduler_type= "linear",
     warmpup_steps= 500,
     load_best_model_at_end=True,
      metric_for_best_model="eval_loss",  
     save_totel_limit=3,                                #limit the number of chckepoints to save
     gradient_accumulation_steps= 2
)

#trainer 
 
trainer= Trainer( model=model, 
                               args= , 
                                train_dataset= train_dataset,
                                eval_dataset= test_dataset )

trainer.train()



### Evaluation#####

#predictions
predictions, labels,  _ = trainer.predict(test_dataset)

#covnert predictions to class labels 
predicted_labels = np.argmax(predictions, axis=1)

#classification report 
print(classification_report(test_labels, predicted_labels, target_names=label_encoder.classes_)

#confusion matrix 

cm=confusion_matrix(test_labels, predicted_labels)
plt.figure(figsize=(10,7))
sns.heatmap(cm,  annot=True, fmt='d', cmap='blues', xticklabels=label_encoder.classes_, yticklabels=label_encoder.classes_)

plt.xlabel("predicted")
plt.ylabel('true')

plt.title("confusion matrix")
plt.show()

###save model and load model#####

trainer.save_model('/content/drive/MyDrive/saved_mental_status_bert')
tokenizer.save_petrained('/content/drive/mydrive/saved_mental_status_bert')

import pickle 
pickle.dump(label_necoder, open("/content/drive/Mydrive/label_encoder.pkl', 'wb'))


#load the model and tokenizer from the saved paths 
model = Automodelforsequenceclassification.from_pretrained("/content/drive/mydrive/saved_mental_status_bert')
tokenizer = autotokenizer.from_pretrained("/content/drive/mydrive/saved_mental_status_bert")

label_encoder = pickle.load(open("/content/drive/mydrive/label_encoder.pkl'), 'rb')


from google.colab import (drive 
drive.mount('/content/drive')


###### detection system###

def detetction(text):
   text = clean_statement(text)
    inputs =  tokenizer(text, return_tensors='pt', padding=true, trunction=true,max_length=200)
    outputs = model(**inputs) 
    logits=  outputs.logits
    predicited_label = torch.argmax(logits, dim=1).item()

    return   label_encoder.inverse_transform( predicted_label)[0]

text= "I am feeling very stressfulll and having headache"

## assuming the detect anxienty function 

for  text in sample_texts :
      predicted_class= detect_anxiety(text)
      print(f"sentence: {text}\n predicted class : {predicted_class} \n")



import streamlit as st 
import torch 
from trasnformers import automodelforsequenceclassification ,a tuotokenizer 
import pickle

#iu app
 st.title("mental health status detection bert")

input_text= st.text_input( "enter your mental state here")

if st.button("detect"):
    predicted_class = detect_anxiety(input_text)
    st.write("predicted status:", predicted_class)




   
     


text = "I am feeling very stressfull and having
   
    
    
    
     
clean_statment 
