spiral=[]
        row=len(matrix)
        col=len(matrix[0])
        row_st=0
        row_end=row-1
        col_st=0
        col_end=col-1
        
        while row_st<=row_end and col_st<=col_end:
            i=row_st
            j=col_st
            while j<=col_end:
                spiral.append(matrix[i][j])
                j+=1
            i+=1
            j-=1  
            row_st+=1
                  
            while i<=row_end:
               spiral.append(matrix[i][j])
               i+=1 
            i-=1
            j-=1  
            col_end-=1  
            
            while j>=col_st:
                spiral.append(matrix[i][j])
                j-=1
            j+=1 
            i-=1   
            row_end-=1

            while i>=row_st:
                spiral.append(matrix[i][j])
                i-=1
            col_st+=1  
            i+=1           
        # spiral.append(matrix[row_st][col_st])
        return spiral