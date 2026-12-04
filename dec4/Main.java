import java.util.ArrayList;
import java.util.Scanner;
public class Main{
    static ArrayList<String> myMethod() {
        ArrayList<String> barcodes = new ArrayList<String>(); // Create an ArrayList object
        Scanner myObj = new Scanner(System.in);  // Create a Scanner object
        System.out.println("Enter data");

        String nextBarCode = myObj.nextLine();
        while(nextBarCode != ""){
            barcodes.add(nextBarCode);  // Read user input

            nextBarCode = myObj.nextLine();
        }
        return barcodes;
    }

    static int first_char_index(String barcode){
        for (char ch : barcode.toCharArray()) {        
            if(ch != '?'){
                return barcode.indexOf(ch);
            }
        }
        return -1;
    }

    public static void main(String[] args){
        ArrayList<String> barcodes = myMethod();
        System.out.println(barcodes);  // Output user input
        int count = 0;
        for (int barcode_index = 0; barcode_index < barcodes.size(); barcode_index++) {
            int first = first_char_index(barcodes.get(barcode_index));
            int smallest_stamp = 32766;

            if (first == -1){ // only ? in barcode we can use any char, even ?
                first = 1;
            }

            for (int stampLength = 1; stampLength < barcodes.get(barcode_index).length() - first; stampLength++) {
                boolean stampLengthOk = true;
                String stamp = barcodes.get(barcode_index).substring(first, first+stampLength);
                for (int i = first; i < barcodes.get(barcode_index).length(); i+= stampLength) {
                    for (int j = 0; j < stampLength; j++) {
                        if(i + j >= barcodes.get(barcode_index).length()){
                            //System.out.println("out of bounds, ok");
                        }
                        else if(barcodes.get(barcode_index).charAt(i+j) == stamp.charAt(j)){
                            //System.out.println("same char, ok!");
                        }
                        else if(barcodes.get(barcode_index).charAt(i+j) == '?'){
                            // System.out.println("Free char, ok");
                        }
                        else if (stamp.charAt(j) == '?'){
                            stamp = stamp.substring(0, j) + barcodes.get(barcode_index).charAt(i+j) + stamp.substring(j+1);
                        }
                        else{
                            // System.out.println("Stamp not ok");
                            stampLengthOk = false;
                        }
                    }
                }
                if(stampLengthOk){
                    // System.out.println(stampLength);
                    if(stampLength < smallest_stamp){
                        smallest_stamp = stampLength;
                    }
                }
            }
            if (smallest_stamp == 32766){
                smallest_stamp = barcodes.get(barcode_index).length() - first;
            }
            // System.out.println("SMALLEST STAMP");
            // System.out.println(smallest_stamp);
            count += smallest_stamp;
        }
        System.out.println(count);



        // char check_char = 'r';
        // int first_index = barcodes.get(barcode_index).indexOf(check_char);
        // for (int diff = 1; diff < barcodes.get(barcode_index).length()-first_index; diff++) {
        //     boolean diff_ok = true;
        //     for (int check_index = first_index; check_index < barcodes.get(barcode_index).length(); check_index += diff) {
        //         if(barcodes.get(barcode_index).charAt(check_index) != check_char){
        //             diff_ok = false;
        //         }
        //     }
        //     if(diff_ok){
        //         System.out.println();
        //         System.out.println(diff);
        //         System.out.println("diff ok");
        //     }

        // }
        // int second_index = barcodes.get(barcode_index).indexOf(check_char, first_index + 1);
        // int diff = (second_index - first_index);
        // boolean diff_ok = true;
        // for (int i = first_index; i <= barcodes.get(barcode_index).length(); i+= diff) {
        //     System.out.println(barcodes.get(barcode_index).charAt(i));
        //     System.out.println(i);
        //     if(barcodes.get(barcode_index).charAt(i) != check_char){
        //         diff_ok = false;
        //     }
        // }
        // if(diff_ok){
        //     System.out.println("diff ok");
        // }

    }
}
