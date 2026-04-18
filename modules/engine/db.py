#!/usr/bin/env python3
"""
database module
"""
import json
import pydoc
from traceback import print_tb

from sqlalchemy import create_engine, and_, or_, func, desc, extract
from sqlalchemy.orm import sessionmaker, scoped_session, aliased
from modules.faculty import *
from modules.cv import *


# from modules import storage
# from modules import storage

from modules.user import User, Role
from modules.base import DB_base
from datetime import datetime, timedelta


from seed import run_seeders

class Db:
    """
    database class
    """

    __db_engine = None
    __db_session = None

    def __init__(self):
        self.__db_engine = create_engine(
            "postgresql+psycopg2://salim:123456@localhost/fud_staff_sys",
            pool_pre_ping=True,
            pool_recycle=1800,
            pool_size=10,
            max_overflow=20
        )

        DB_base.metadata.create_all(bind=self.__db_engine)

        self.session()
        run_seeders(self.__db_session)


    def all(self, cls_name):
        """

        :param cls:
        :return:
        """

        try:
            cls_name = globals()[cls_name]
        except Exception:
            return []

        # from modules.admin import Admin
        return self.__db_session.query(cls_name).all()


    def session(self):
        """

        :return:
        """

        # Db.db_session = scoped_session(
        #     sessionmaker(bind=self.__db_engine)
        # )

        sess_factory = sessionmaker(bind=self.__db_engine, expire_on_commit=False)
        Session = scoped_session(sess_factory)
        self.__db_session = Session

    def save(self, obj):
        """

        :return:
        """
        self.__db_session.add(obj)
        self.__db_session.commit()

    def add(self, obj):
        """

        :return:
        """
        self.__db_session.add(obj)

    def commit(self):
        """

        :return:
        """
        self.__db_session.commit()

    def update(self, obj, **kwarg):
        """

        :param kwargs:
        :return:
        """
        if obj and isinstance(obj, object):
        #     for key, value in kwarg.items():
        #         if key in obj.to_dict():
        #             setattr(obj, key, value)
        #             # obj.updated_at = datetime.utcnow()
        #             print("{} updated successifully".format(key))
        #         else:
        #             print("invalid key {}".format(key))
        #     self.__session.commit()
        #     print("record updated successifully")
        #     return True
        # return False

            if len(kwarg) == 1:
                key = next(iter(kwarg))
                setattr(obj, key, kwarg.get(key))
                # self.updated_at = datetime.utcnow()

                self.__db_session.commit()

            if len(kwarg) > 1:
                for key, value in kwarg.items():
                    # if value is not None and value != "":
                    setattr(obj, key, value)

                # self.updated_at = datetime.utcnow()
                self.__db_session.commit()
        return False


    def delete(self, obj):
        """

        """
        if obj and isinstance(obj, object):
            self.__db_session.delete(obj)
            self.__db_session.commit()
            return True
        return False

    def remove(self, obj):
        """

        """
        if obj and isinstance(obj, object):
            self.__db_session.delete(obj)
            return True
        return False


    def close(self):
        """

        """
        if self.__db_session != None:
            self.__db_session.remove()


    @staticmethod
    def is_valid_cls(cls):
        """
        this method return true if class is a valid one
        else False
        """

        if isinstance(cls, str):
            try:
                cls = globals()[cls]
                return cls
            except Exception:
                return False
        return False

    def find_obj_by_key(self, cls, **kwarg):
        """
        this method return cls obj base on the key value
        if it exist else error
        """

        cls = self.is_valid_cls(cls)
        if cls is False:
            return None

        if len(kwarg) >= 2:
            filters = []

            for key, value in kwarg.items():
                filters.append(getattr(cls, key) == value)
                print(filters)

            result = self.__db_session.query(cls).filter(
                *filters
            ).first()

            return result
        elif len(kwarg) == 1:

            key = next(iter(kwarg))
            value = kwarg.get(key)
            print(key, value)
            result = (self.__db_session.query(cls)
                      .filter(getattr(cls, key) == value).first())

            return result

        elif len(kwarg) == 0:

            result = self.__db_session.query(
                cls
            ).first()

            return result

        else:
            return None

    def find_many_by_key(self, cls, **kwarg):
        """
        this method return cls obj base on the key value
        if it exist else error
        """

        cls = self.is_valid_cls(cls)
        if cls is False:
            return None

        if len(kwarg) >= 2:
            filters = []

            for key, value in kwarg.items():
                filters.append(getattr(cls, key) == value)
                print(filters)

            result = self.__db_session.query(cls).filter(
                *filters
            ).all()

            return result
        elif len(kwarg) == 1:

            key = next(iter(kwarg))
            value = kwarg.get(key)
            print(key, value)
            result = (self.__db_session.query(cls)
                      .filter(getattr(cls, key) == value).all())
            return result

        elif len(kwarg) == 0:

            result = self.__db_session.query(
                cls
            ).all()

            return result

        else:
            return []


    def get_all_roles(self):
        """

        """

        # SalesTax = aliased(Tax)
        # PurchaseTax = aliased(Tax)


        roles = (self.__db_session.query(Role).order_by(Role.created_at).all())

        ls = []
        for r in roles:
            # if r.role_name == "user":
            #     r.role_name = "admin"
            ls.append(r.to_dict())


        return ls

