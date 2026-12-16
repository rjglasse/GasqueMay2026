;;;; hello-world.lisp
;;;; Homoiconicity makes the program more honest:
;;;; the code IS the data IS the greeting.

(defun greeting ()
  "Hello, World!")

(defun greet (&optional (out *standard-output*))
  (format out "~a~%" (greeting)))

(greet)
