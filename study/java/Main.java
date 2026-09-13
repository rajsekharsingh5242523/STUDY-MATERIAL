class Car {
    void vehicleType() {
        System.out.println("Car");
    }

    Car() {
        System.out.println("Car");
    }
}

class Maruti extends Car {
    void brand() {
        System.out.println("Maruti");
    }

    void speed(int value) {
        System.out.println("speed: " + value);
    }

    Maruti() {
        System.out.println("sub class name");
    }
}

class Baleno extends Maruti {
    @Override
    void speed(int value) {
        System.out.println("speed: " + value);
    }

    Baleno() {
        System.out.println("model name");
    }
}

class Main {
    public static void main(String[] args) {
        Baleno obj = new Baleno();
        obj.vehicleType();
        obj.brand();
        obj.speed(200);
    }
}
