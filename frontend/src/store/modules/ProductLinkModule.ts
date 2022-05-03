import { IProductLink } from "@/core/data/product-links";
import { Actions, Mutations } from "@/store/enums/StoreEnums";
import store from "@/store";
import { Module, Action, Mutation, VuexModule } from "vuex-module-decorators";
import ApiService from "@/core/services/ApiService";
import Endpoints from "@/core/http/endpoints";

interface IProductLinkModule {
  product_link_list: IProductLink[];
  product_link: IProductLink;
  errors: string;
}

@Module({ dynamic: true, store, name: "product_link" })
export default class ProductLinkModule
  extends VuexModule
  implements IProductLinkModule
{
  product_link_list: IProductLink[] = [];
  product_link = {} as IProductLink;
  errors = "";

  get getProductLinkErrors() {
    return this.errors;
  }

  get getProductLinkList(): IProductLink[] {
    return this.product_link_list;
  }

  @Mutation
  [Mutations.SET_ERROR](error) {
    this.errors = { ...error };
  }

  @Mutation
  [Mutations.REMOVE_PRODUCT_LINK](id) {
    this.product_link = this.product_link_list[id];
  }

  @Mutation
  [Mutations.LOAD_PRODUCT_LINK_LIST](product_link_list) {
    this.product_link_list = product_link_list;
  }

  @Action
  [Actions.ADD_PRODUCT_LINK](product_link) {
    return ApiService.post(Endpoints.PRODUCT_LINK, product_link)
      .then(({ data }) => {
        this.context.commit(Mutations.LOAD_PRODUCT_LINK, data);
      })
      .catch(({ response }) => {
        this.context.commit(Mutations.SET_ERROR, response.data.errors);
      });
  }

  @Action
  [Actions.DELETE_PRODUCT_LINK](product_link) {
    return ApiService.delete(Endpoints.PRODUCT_LINK, product_link.id)
      .then(({ data }) => {
        this.context.commit(Mutations.REMOVE_PRODUCT_LINK, data);
      })
      .catch(({ response }) => {
        this.context.commit(Mutations.SET_ERROR, response.data.errors);
      });
  }

  @Action
  [Actions.LIST_PRODUCT_LINK]() {
    return ApiService.get_all(Endpoints.PRODUCT_LINK)
      .then(({ data }) => {
        this.context.commit(Mutations.LOAD_PRODUCT_LINK_LIST, data);
      })
      .catch(({ response }) => {
        this.context.commit(Mutations.SET_ERROR, response.data.errors);
      });
  }
}
