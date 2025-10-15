import csv
import pandas as pd
from pprint import pprint


def csv_module_energy_drink_cleaner(input_file):
    """
    QUESTION 01

    If you got full points for Question 4 on HW02, copy and paste your solution here! 
    Change the name of the file you're writing out to be "cleaned_energy_drinks_2.csv".

    The prompt is below, in case you did not get full points on the question and need to redo it.

    You have been given a big dataset containing info on a bunch of different 
    energy drinks. The dataset is pretty messy, and you want to clean 
    it up to be easier to work with. Below are some steps to help with cleaning.

    1. Drop the "Cals" and "Caffeine Content" columns.

    2. Drop any rows that have missing data ("?") in the Drink Name, 
       Brand, Flavor, Carbonated, Artificial Sweeteners, or Vegan Friendly 
       columns.

    3. Replace missing data in the Color column to be "Clear", and 
       change missing data in the Notes column to be "None".

    4. Replace any missing data in the Calories, Caffeine (mg), Sugar (g), Price (USD), 
       Taurine (mg), Sodium (mg), and Popularity with the averages 
       of the recorded data for those columns, rounded to two decimal places. 
       Remove any units associated with these values.

        --- HINT ---
        *Convert all numerical values to floats, rounded to two decimal places*

    5. In the Carbonated, Artificial Sweeteners, and Vegan Friendly columns, 
       all values should be converted to be either "TRUE" or "FALSE" depending on 
       that row's current value.

    6. Write this cleaned dataset to a CSV file called "cleaned_energy_drinks_2.csv"
       and return it as a list of lists.


    Args:
        input_file (str)

    Returns:
        list of lists

    >>> pprint(energy_drink_cleaner("energy_drinks_messy.csv"))
    
    [['Drink Name','Brand','Flavor','Calories' ,'Caffeine (mg)','Sugar (g)','Price (USD)','Carbonated','Color','Artificial Sweeteners','Taurine (mg)','Sodium (mg)','Vegan Friendly','Popularity Score','Notes'],
    ['Bang Watermelon','Bang','Watermelon',241.0,199.0,0.0,1.85,'FALSE','Orange','FALSE',286.0,351.0,'FALSE',3.8,'Seasonal'],
    ['Xyience Berry','Xyience','Berry',237.0,130.0,0.0,3.68,'FALSE','Green','FALSE',385.0,225.33,'TRUE',1.0,'Seasonal'],

    ...

    ['Reign Tropical (Test Variant)','Reign','Tropical',139.0,112.0,0.0,1.59,'FALSE','Clear','FALSE',190.0,110.0,'FALSE',9.1,'High caffeine warning'],
    ['AMP Citrus (Test Variant)','AMP','Citrus',236.0,273.0,6.0,1.52,'TRUE','Clear','TRUE',418.0,290.0,'FALSE',2.9,'None']

    91 rows x 15 columns

    """
    with open(input_file) as f:
        reader = csv.reader(f)
        reader = list(reader)
        header = reader[0][:14] + [reader[0][16]]

        length= len(reader) 
        #length = length +1
    

        total_rows = range(length)
        
                
        new_reader =[]
        for i in total_rows:
            new_reader.append(reader[i][:14] + [reader[i][16]])
        drink_name_idx = header.index("Drink Name")
        brand_idx = header.index("Brand")
        flavor_idx = header.index("Flavor")
        carb_idx = header.index("Carbonated")
        sweet_idx = header.index("Artificial Sweeteners")
        vegan_idx = header.index("Vegan Friendly")
        new_reader = list(new_reader)
        #print(new_reader)
        new_rows =[]
        for row in new_reader[1:]:
            if row[drink_name_idx] != '?' and row[brand_idx] != '?' and row[flavor_idx] != '?' and row[carb_idx] != '?' and row[sweet_idx] != '?'  and row[vegan_idx] != '?':
                new_rows.append(row)
        new_rows = list(new_rows)
        color_idx = header.index("Color")
        Notes_idx = header.index("Notes")

        #Step 3
        for row in new_rows:
            if row[color_idx] == ' ' or row[color_idx] == "?":
                row[color_idx] = 'Clear'
            if row[Notes_idx] == ' ' or row[Notes_idx] == "?":
                row[Notes_idx] = 'None'




        calories_sum = 0
        calories_count =0
        caffeine_sum = 0
        caffeine_count =0
        sugar_sum =0
        sugar_count =0
        price_sum =0
        price_count=0
        taurine_sum =0
        taurine_count = 0
        sodium_sum =0
        sodium_count =0
        popularity_sum =0
        popularity_count = 0
        calories_idx = header.index("Calories")
        caffeine_idx = header.index("Caffeine (mg)")
        sugar_idx = header.index("Sugar (g)")
        price_idx = header.index("Price (USD)")
        taurine_idx = header.index("Taurine (mg)")
        sodium_idx = header.index("Sodium (mg)")
        pop_idx = header.index("Popularity Score")
        for row in new_rows:
        
            if row[calories_idx] != '?':
                calories = row[calories_idx].replace('kcal','').strip()
                calories_sum = calories_sum + float(calories)
                calories_count+=1
            if row[caffeine_idx] != '?':    
                caffeine = row[caffeine_idx].replace('mg', '').strip()
                caffeine_sum = caffeine_sum + float(caffeine)
                caffeine_count+=1
            if row[sugar_idx] != '?':       
                sugar = row[sugar_idx].replace('g', '').strip()
                sugar_sum = sugar_sum + float(sugar)
                sugar_count+=1
            if row[price_idx] != '?':       
                price = row[price_idx].replace('$','').strip()
                price_sum = price_sum + float(price)
                price_count+=1
            if row[taurine_idx] != '?':     
                taurine = row[taurine_idx].replace('mg','').strip()
                taurine_sum = taurine_sum + float(taurine)
                taurine_count+=1
            if row[sodium_idx] != '?':  
                sodium = row[sodium_idx].replace("mg", '').strip()
                sodium_sum = sodium_sum + float(sodium)
                sodium_count+=1
            if row[pop_idx] != '?':     
                popularity = row[pop_idx]
                popularity_sum = popularity_sum + float(popularity)
                popularity_count +=1
        cal_avg = round(calories_sum/calories_count,2)
        caf_avg = round(caffeine_sum/caffeine_count,2)          
        sug_avg = round(sugar_sum/sugar_count,2)
        pri_avg = round(price_sum/price_count,2)
        tau_avg = round(taurine_sum/taurine_count,2)
        sod_avg = round(sodium_sum/sodium_count,2)
        pop_avg = round(popularity_sum/popularity_count,2)          

        for row in new_rows:
            if row[calories_idx] == '?':
                row[calories_idx] = cal_avg
            else:
                row[calories_idx] = float(row[calories_idx].replace('kcal','').strip())
            if row[caffeine_idx] == "?":
                row[caffeine_idx] = caf_avg
            else:
                row[caffeine_idx] = float(row[caffeine_idx].replace('mg', '').strip())
            if row[sugar_idx] == "?":
                row[sugar_idx] = sug_avg
            else:
                row[sugar_idx]= float(row[sugar_idx].replace('g', '').strip())
            if row[price_idx] == "?":
                row[price_idx] = pri_avg
            else:
                row[price_idx] = float(row[price_idx].replace('$','').strip())
            if row[taurine_idx] == "?":
                row[taurine_idx] = tau_avg
            else:
                row[taurine_idx] = float(row[taurine_idx].replace('mg','').strip())
            if row[sodium_idx] == "?":
                row[sodium_idx]= sod_avg
            else:
                row[sodium_idx] = float(row[sodium_idx].replace("mg", '').strip())
            if row[pop_idx] == "?":
                row[pop_idx] = pop_avg
            else:
                row[pop_idx] = float(row[pop_idx])

        for row in new_rows:
            if row[sweet_idx] == "1" or row[sweet_idx] =='Y' or row[sweet_idx] == "Yes" or row[sweet_idx] =="True":
                row[sweet_idx] = "TRUE"
            elif row[sweet_idx] == "0" or row[sweet_idx]== 'N' or row[sweet_idx] == 'No' or row[sweet_idx] == "False":
                row[sweet_idx] = "FALSE"
    
        for row in new_rows:
            if row[vegan_idx] == "1" or row[vegan_idx] =='Y' or row[vegan_idx] =='Yes' or row[vegan_idx] == "True":
                row[vegan_idx] = "TRUE"
            elif row[vegan_idx] == "0" or row[vegan_idx] == 'N' or row[vegan_idx] == 'No' or row[vegan_idx] == "False":
                row[vegan_idx] = "FALSE"
            
        for row in new_rows:
            if row[carb_idx] == "1" or row[carb_idx] =='Y' or row[carb_idx] =='Yes' or row[carb_idx] == "True":
                row[carb_idx] = "TRUE"
            elif row[carb_idx] == "0" or row[carb_idx] == 'N' or row[carb_idx] == 'No' or row[carb_idx] == 'False' :
                row[carb_idx] = "FALSE"
            
            
        with open("cleaned_energy_drinks_2.csv", "w") as f2:
            writer = csv.writer(f2)
            writer.writerow(header)
            writer.writerows(new_rows)
        final_list = [header] + new_rows
        return final_list
            


def pandas_energy_drink_cleaner(input_file):
    """
    QUESTION 02

    Now, do the above question with Pandas! Do all of the steps above, but instead of returning a list of lists, return a Pandas dataframe.
    Write the DataFrame out to a file called "pandas_cleaned_energy_drinks.csv". Do not reset your indexes.

    Args:
        input_file (str)
    
    Returns:
        Pandas DataFrame

    >>> print(pandas_energy_drink_cleaner("energy_drinks_messy.csv"))

            Question 02
                                     Drink Name  ...                  Notes
        1                       Bang Watermelon  ...               Seasonal
        3                         Xyience Berry  ...               Seasonal
        4                  Celsius Coffee Blend  ...               Seasonal
        6                         Bang Original  ...               Seasonal
        8                          NOS Original  ...             New flavor
        ..                                  ...  ...                    ...
        143     Reign Zero Sugar (Test Variant)  ...  Popular with athletes
        145  Red Bull Zero Sugar (Test Variant)  ...  Popular with athletes
        146        Xyience Mango (Test Variant)  ...               Seasonal
        149       Reign Tropical (Test Variant)  ...  High caffeine warning
        150           AMP Citrus (Test Variant)  ...                   None

        [90 rows x 15 columns]

    """
    # Step 1: Read the CSV file
    df = pd.read_csv(input_file)
    
    # Step 1: Drop the "Cals" and "Caffeine Content" columns
    columns_to_drop = ['Cals', 'Caffeine Content']
    df = df.drop(columns=columns_to_drop, errors='ignore')
    
    # Step 2: Drop any rows that have missing data ("?") in specific columns
    required_columns = ['Drink Name', 'Brand', 'Flavor', 'Carbonated', 'Artificial Sweeteners', 'Vegan Friendly']
    for col in required_columns:
        if col in df.columns:
            df = df[df[col] != '?']
    
    # Step 3: Replace missing data in Color and Notes columns
    if 'Color' in df.columns:
        df['Color'] = df['Color'].replace(['?', ' ', ''], 'Clear')
    if 'Notes' in df.columns:
        df['Notes'] = df['Notes'].replace(['?', ' ', ''], 'None')
    
    # Step 4: Replace missing numerical data with averages
    numerical_columns = ['Calories', 'Caffeine (mg)', 'Sugar (g)', 'Price (USD)', 'Taurine (mg)', 'Sodium (mg)', 'Popularity Score']
    
    for col in numerical_columns:
        if col in df.columns:
            # Clean the column by removing units and converting to numeric
            df[col] = df[col].astype(str)
            
            # Remove units
            if 'Calories' in col:
                df[col] = df[col].str.replace('kcal', '', regex=False)
            elif 'mg' in col:
                df[col] = df[col].str.replace('mg', '', regex=False)
            elif 'Sugar' in col:
                df[col] = df[col].str.replace('g', '', regex=False)
            elif 'Price' in col:
                df[col] = df[col].str.replace('$', '', regex=False)
            
            # Strip whitespace
            df[col] = df[col].str.strip()
            
            # Replace '?' with NaN for calculation
            df[col] = df[col].replace('?', pd.NA)
            
            # Convert to numeric
            df[col] = pd.to_numeric(df[col], errors='coerce')
            
            # Calculate mean and fill missing values
            col_mean = df[col].mean()
            col_mean_rounded = round(col_mean, 2)
            df[col] = df[col].fillna(col_mean_rounded)
            
            # Round to 2 decimal places
            df[col] = df[col].round(2)
    
    # Step 5: Convert boolean columns to TRUE/FALSE
    boolean_columns = ['Carbonated', 'Artificial Sweeteners', 'Vegan Friendly']
    
    for col in boolean_columns:
        if col in df.columns:
            # Convert various representations to TRUE/FALSE
            df[col] = df[col].astype(str)
            
            # Map different representations to TRUE/FALSE
            true_values = ['1', 'Y', 'Yes', 'True', 'true', 'TRUE']
            false_values = ['0', 'N', 'No', 'False', 'false', 'FALSE']
            
            df[col] = df[col].apply(lambda x: 'TRUE' if x in true_values else 'FALSE' if x in false_values else x)
    
    # Step 6: Write to CSV file
    df.to_csv("pandas_cleaned_energy_drinks.csv", index=False)
    
    return df


if __name__ == "__main__":
    # Test the pandas function
    print("Testing Pandas function:")
    result_pandas = pandas_energy_drink_cleaner("energy_drinks_messy.csv")
    print(result_pandas)