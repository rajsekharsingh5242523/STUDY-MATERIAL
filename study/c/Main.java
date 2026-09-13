import java.util.*;

class Hotel{
    static class Room{

        String roomType ="";
        double pricePerNigh = 0.0 ;
        int nightsBooked = 0 ;
        double total = 0.0;

        public Room(String roomType, double pricePerNight,int nightsBooked) {
            this.roomType = roomType;
            this.pricePerNigh = pricePerNigh;
            this.nightsBooked =nightsBooked;
            this.total = pricePerNight * nightsBooked;
        }


        class BookingDetails{
            void displayBookingDetails(boolean spa, boolean breakfast,boolean parking){
                System.out.printf("Room Type: %s\n",roomType);
                System.out.printf("Price per night: %.2f \n",pricePerNigh);
                System.out.printf("Total room price for %d nights: %.2f\n",nightsBooked,total);

                
                
                if(spa == true){
                    total += 100.00;
                    System.out.println("Spa Service: 100.00\n");
                }
                if(breakfast == true){
                    total += 30.00;
                    System.out.println("Breakfast: 30.00\n");
                }
                if(parking == true){
                    total += 50.00;
                    System.out.println("Parking: 50.00\n");
                }
                System.out.printf("Total cost for stay: %.2f\n",total);  
            }
        
        }
    }
}



public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        
        String roomType = scanner.nextLine();
        double pricePerNight = scanner.nextDouble();
        int nightsBooked = scanner.nextInt();
        
        boolean spa = scanner.nextBoolean();
        boolean breakfast = scanner.nextBoolean();
        boolean parking = scanner.nextBoolean();
        
        Hotel.Room room = new Hotel.Room(roomType, pricePerNight, nightsBooked);
        Hotel.Room.BookingDetails bookingDetails = room.new BookingDetails();
        bookingDetails.displayBookingDetails(spa, breakfast, parking);
        
        scanner.close();
    }
}

