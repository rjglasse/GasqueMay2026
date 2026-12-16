public class Greeter {
    private final String message;

    public Greeter(String message) {
        this.message = getGreeting();
    }

    public String getGreeting() {
        return this.message;
    }

    public void greet() {
        System.out.println(getGreeting());
    }
}
