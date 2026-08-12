package main

import (
	"fmt"
	"sync"
	"time"
)

func main() {
	var printers = make(chan int, 3) // semaphore with 3 permits
	var wg sync.WaitGroup
	for i := 1; i < 10; i++ {
		wg.Add(1)
		go func(user int) {
			defer wg.Done()
			printers <- user // acquire printer: decrement semaphore, write to the channel
			fmt.Printf("User %d is printing\n", user)
			time.Sleep(1 * time.Second)
			fmt.Printf("User %d finished printing\n", user)
			u := <- printers // release printer: increment semaphore, read from the channel
			fmt.Printf("User %d released one of the printers\n", u)
		}(i)
	}
	wg.Wait()
}