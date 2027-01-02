A small program that can communicate with the model programmatically, control its behaviour, and use it as an actual component in an AI application

both with streaming = True & False

Stream=False - 	stream=True
response.json() - 	response.iter_lines()
Waits for complete response	 -         

            Processes chunks as they arrive
Prints complete answer -  Prints progressively