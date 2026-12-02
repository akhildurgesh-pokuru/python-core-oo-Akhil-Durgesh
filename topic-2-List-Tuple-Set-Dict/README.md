# python-core-oo-Akhil-Durgesh
Python Core and Object-Oriented Python training programs.

Date: 30.12.2026

Implemented Files/Features:

         1) Hospital OPD Queue
         2) Delivery Route Way Points
         3) Multi Ware House Stock Consolidation
         4) Social Network Follow Suggestions
         5) Card Fraud Velocity Detector

1) Hospital OPD Queue:
     
        * queues patients accoring to they emergency
        * types of patients: normal and emergency
        * registering the patient's one by one if they dont have the emergency
        * if emergency occurs, add the patient at the beginning of the queue
        * operations: 
                    * register
                    * emergency
                    * cancel
        * printing the served list and waiting list
   
2) Delivery Route Way Points :
   
        * create the list with latitude and longitude
        * extract start and last coordinates 
        * split the latitude and longitude
        * created a bounding box, that extracts minimum and maximum for both latitude and longitude
        * created a try and except block for handling modification of the coordinates that raises an type error

3) Multi Ware House Stock Consolidation :
   
        * Warehouse A : contains some items
        * Warehouse B : containd some items
        * merged WareHouse : contains items merged from both A and warehouse's
        * created a for loop where we need to add comare 2 warehouses and merge the quantity into merged warehouse 
        * setted the threshold to 10 for calculating low stock items
        * Finally printing the Merged Stock items and Low stock items

4) Social Network Follow Suggestions :
   
         This Python program implements a simple Friend Recommendation System using nested dictionaries and sets. It identifies potential friends for a given user based on their existing connections.

        - User: Selects the user for whom friend suggestions need to be generated.
        - Followers: Contains the list of users followed by each user.
        - Suggestions: Stores potential friends who are followed by the user's existing connections.
        - Nested For Loop: Iterates through the user's connections and checks their connections to identify potential suggestions.
        - Conditions: Checks three conditions:

          1. The suggested user should not already be followed by the selected user.
          2. The suggested user should not be the selected user itself.
          3. The suggested user should not already exist in the suggestions list.

        - Final Output: Prints the list of recommended users based on mutual connections.

5) Card Fraud Velocity Detector :

        # Credit Card Fraud Detection Using Sliding Windows

        ## Project Description

        **Industry Scenario:** A payments company monitors card transactions to identify suspicious activities based on transaction frequency and device usage.

        - **Transactions:** Contains transaction ID, card ID, device ID, and timestamp.
        - **Velocity Detection:** Uses a dictionary of deques to store transactions for each card and checks whether more than 3 transactions occur within 60 seconds.
        - **Device Hopping Detection:** Uses sets and dictionaries to track distinct devices used by each card within a 10-minute (600 seconds) window.
        - **Sliding Window:** Removes expired transactions from the deque when they fall outside the specified time limits.
        - **Threshold:** Sets the transaction threshold to more than 3 transactions within 60 seconds and 3 or more distinct devices within 10 minutes.
        - **Alert Generation:** Emits the first transaction that violates each rule and identifies it as either `VELOCITY` or `DEVICE_HOPPING`.
        - **Duplicate Prevention:** Uses sets to ensure that each card generates only one alert for each rule.
        - **Final Output:** Prints the transaction ID and corresponding fraud detection alert.

        ## Sample Output

        ```text
        [('T4', 'VELOCITY'), ('T7', 'DEVICE_HOPPING')]
        ```

        ## Concepts Used

        - Python Dictionaries (`defaultdict`)
        - Deque (`collections.deque`)
        - Sets
        - Sliding Window Technique
        - Nested Dictionaries
        - Conditional Statements
        - Sorting and Lambda Functions
        - Queue Operations (`append()`, `popleft()`)

        ## Conclusion

        This program demonstrates a basic real-time credit card fraud detection approach using sliding windows and efficient data structures. It identifies suspicious transaction patterns by monitoring transaction frequency and distinct device usage within predefined time intervals.