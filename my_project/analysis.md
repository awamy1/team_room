# User
 - image
 - password
 - email
 - username
 - name

# Room
 - title
 - description
 - rooom_id(8 random characters)
 - is_completed(boolean default= false)
 - created_at(auto_add)
 - members(ManyToMany)
 - admin (OneToMany)

# TODO
 - title
 - room(OneToMany)
 - is_completed(boolean default= false)
 - created_at(auto_add)

# message
 - title
 - room(OneToMany with Room)
 - member(OneToMany with User)
 - created_at