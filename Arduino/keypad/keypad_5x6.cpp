  char keys[6][5]={
   {'<','d','j','5','x'},
   {'*','c','i','4','0'},
   {'-','b','h','4','9'},
   {'a','g','3','8','x'},
   {'.','f','2','7','x'},
   {'>','e','1','6','x'}
  };
 
int debounceTime=20;
int rows[] = {8,9,10,11,12,13};    // size= 6
int cols[] = {14,15,16,17,18};     // size =5

const int rowCount=  sizeof(rows)/sizeof(rows[0]);  // 6
const int colCount=  sizeof(cols)/sizeof(cols[0]); // 5


char getKey(){
    char key=0;
    for(int i=0; i<colCount; i++){
        digitalWrite(cols[i], LOW);
        for(int j=0; j<rowCount; j++){
            if(digitalRead(rows[j])==LOW){
                key=keys[j][i];
               /* Serial.print("Rows: ");
                Serial.print(rows[j]);
                Serial.println("");

                Serial.print("Cols: ");
                Serial.print(cols[i]);
                Serial.println("");*/
                
            }         
        }
    digitalWrite(cols[i],HIGH);
    } 
    return key;
}

void setup(){
    Serial.begin(9600);

    for(int i=0; i<rowCount; i++){  // SETS PINS 8-13 AS INPUT HICH
        pinMode(rows[i], INPUT);  
        digitalWrite(rows[i],HIGH);
    }

   for(int i=0; i<colCount; i++){ // SETS PINS 14-18 AS OUTPUT HIGH
        pinMode(cols[i], OUTPUT);
        digitalWrite(cols[i], HIGH);  
    }
} // END SETUP


void loop() {
  Serial.println(getKey());

  
  delay(1500);
 }
   



     




